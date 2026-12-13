# messenger.proto.xmpp.extensions.shared_handlers runtime API

- Module: messenger.proto.xmpp.extensions.shared_handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:32Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.extensions.shared_handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "IQChildHandler", 
    "IQHandler", 
    "ProxyHandler", 
    "PyHandler", 
    "absolute_import"
  ]
}

### messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_index", 
    "getFilterString", 
    "handleTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyHandler"
  ]
}

### messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler.getFilterString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler"
}

### messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler.handleTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler"
}

### messenger.proto.xmpp.extensions.shared_handlers.IQHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getFilterString"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyHandler"
  ]
}

### messenger.proto.xmpp.extensions.shared_handlers.IQHandler.getFilterString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_handlers.IQHandler"
}

### messenger.proto.xmpp.extensions.shared_handlers.ProxyHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getFilterString"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyHandler"
  ]
}

### messenger.proto.xmpp.extensions.shared_handlers.ProxyHandler.getFilterString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_handlers.ProxyHandler"
}

### messenger.proto.xmpp.extensions.shared_handlers.PyHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ext", 
    "clear", 
    "getFilterString", 
    "handleTag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.extensions.shared_handlers.PyHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_handlers.PyHandler"
}

### messenger.proto.xmpp.extensions.shared_handlers.PyHandler.getFilterString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_handlers.PyHandler"
}

### messenger.proto.xmpp.extensions.shared_handlers.PyHandler.handleTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_handlers.PyHandler"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler.handleTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler — INHERITS → messenger.proto.xmpp.extensions.PyHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.shared_handlers.IQHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_handlers.IQHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_handlers.IQHandler — INHERITS → messenger.proto.xmpp.extensions.PyHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.shared_handlers.ProxyHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_handlers.ProxyHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_handlers.ProxyHandler — INHERITS → messenger.proto.xmpp.extensions.PyHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.shared_handlers.PyHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_handlers.PyHandler.clear (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_handlers.PyHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_handlers.PyHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_handlers.PyHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_handlers.PyHandler.handleTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_handlers.PyHandler — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:32Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
