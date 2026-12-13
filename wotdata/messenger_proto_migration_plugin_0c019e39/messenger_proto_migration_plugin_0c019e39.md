# messenger.proto.migration.plugin runtime API

- Module: messenger.proto.migration.plugin
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:27Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### messenger.proto.migration.plugin

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "IProtoPlugin", 
    "MigrationPlugin", 
    "PROTO_TYPE", 
    "absolute_import", 
    "contacts", 
    "g_messengerEvents", 
    "g_settings", 
    "messages", 
    "weakref"
  ]
}

### messenger.proto.migration.plugin.IProtoPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "clear", 
    "connect", 
    "disconnect", 
    "goToReplay", 
    "init", 
    "isConnected", 
    "setFilters", 
    "view"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.migration.plugin.IProtoPlugin.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.plugin.IProtoPlugin"
}

### messenger.proto.migration.plugin.IProtoPlugin.connect

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.plugin.IProtoPlugin"
}

### messenger.proto.migration.plugin.IProtoPlugin.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.plugin.IProtoPlugin"
}

### messenger.proto.migration.plugin.IProtoPlugin.goToReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.plugin.IProtoPlugin"
}

### messenger.proto.migration.plugin.IProtoPlugin.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.plugin.IProtoPlugin"
}

### messenger.proto.migration.plugin.IProtoPlugin.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.plugin.IProtoPlugin"
}

### messenger.proto.migration.plugin.IProtoPlugin.setFilters

- Kind: method
- Signature: (self, msgFilterChain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.plugin.IProtoPlugin"
}

### messenger.proto.migration.plugin.IProtoPlugin.view

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.plugin.IProtoPlugin"
}

### messenger.proto.migration.plugin.MigrationPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_MigrationPlugin__bw2Proto", 
    "_MigrationPlugin__bwProto", 
    "_MigrationPlugin__contacts", 
    "_MigrationPlugin__messages", 
    "_MigrationPlugin__onPluginConnected", 
    "_MigrationPlugin__onPluginDisconnected", 
    "_MigrationPlugin__xmppProto", 
    "clear", 
    "connect", 
    "contacts", 
    "disconnect", 
    "isConnected", 
    "messages"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoPlugin"
  ]
}

### messenger.proto.migration.plugin.MigrationPlugin._MigrationPlugin__onPluginConnected

- Kind: method
- Signature: (self, protoType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.plugin.MigrationPlugin"
}

### messenger.proto.migration.plugin.MigrationPlugin._MigrationPlugin__onPluginDisconnected

- Kind: method
- Signature: (self, protoType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.plugin.MigrationPlugin"
}

### messenger.proto.migration.plugin.MigrationPlugin.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.plugin.MigrationPlugin"
}

### messenger.proto.migration.plugin.MigrationPlugin.connect

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.plugin.MigrationPlugin"
}

### messenger.proto.migration.plugin.MigrationPlugin.contacts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.migration.plugin.MigrationPlugin"
}

### messenger.proto.migration.plugin.MigrationPlugin.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.plugin.MigrationPlugin"
}

### messenger.proto.migration.plugin.MigrationPlugin.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.plugin.MigrationPlugin"
}

### messenger.proto.migration.plugin.MigrationPlugin.messages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.migration.plugin.MigrationPlugin"
}

### messenger.proto.migration.plugin.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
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

- messenger.proto.migration.plugin.IProtoPlugin — DECLARES_METHOD → messenger.proto.migration.plugin.IProtoPlugin.clear (Runtime class dictionary)
- messenger.proto.migration.plugin.IProtoPlugin — DECLARES_METHOD → messenger.proto.migration.plugin.IProtoPlugin.connect (Runtime class dictionary)
- messenger.proto.migration.plugin.IProtoPlugin — DECLARES_METHOD → messenger.proto.migration.plugin.IProtoPlugin.disconnect (Runtime class dictionary)
- messenger.proto.migration.plugin.IProtoPlugin — DECLARES_METHOD → messenger.proto.migration.plugin.IProtoPlugin.goToReplay (Runtime class dictionary)
- messenger.proto.migration.plugin.IProtoPlugin — DECLARES_METHOD → messenger.proto.migration.plugin.IProtoPlugin.init (Runtime class dictionary)
- messenger.proto.migration.plugin.IProtoPlugin — DECLARES_METHOD → messenger.proto.migration.plugin.IProtoPlugin.isConnected (Runtime class dictionary)
- messenger.proto.migration.plugin.IProtoPlugin — DECLARES_METHOD → messenger.proto.migration.plugin.IProtoPlugin.setFilters (Runtime class dictionary)
- messenger.proto.migration.plugin.IProtoPlugin — DECLARES_METHOD → messenger.proto.migration.plugin.IProtoPlugin.view (Runtime class dictionary)
- messenger.proto.migration.plugin.IProtoPlugin — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.migration.plugin.MigrationPlugin — DECLARES_METHOD → messenger.proto.migration.plugin.MigrationPlugin._MigrationPlugin__onPluginConnected (Runtime class dictionary)
- messenger.proto.migration.plugin.MigrationPlugin — DECLARES_METHOD → messenger.proto.migration.plugin.MigrationPlugin._MigrationPlugin__onPluginDisconnected (Runtime class dictionary)
- messenger.proto.migration.plugin.MigrationPlugin — DECLARES_METHOD → messenger.proto.migration.plugin.MigrationPlugin.clear (Runtime class dictionary)
- messenger.proto.migration.plugin.MigrationPlugin — DECLARES_METHOD → messenger.proto.migration.plugin.MigrationPlugin.connect (Runtime class dictionary)
- messenger.proto.migration.plugin.MigrationPlugin — DECLARES_METHOD → messenger.proto.migration.plugin.MigrationPlugin.disconnect (Runtime class dictionary)
- messenger.proto.migration.plugin.MigrationPlugin — DECLARES_METHOD → messenger.proto.migration.plugin.MigrationPlugin.isConnected (Runtime class dictionary)
- messenger.proto.migration.plugin.MigrationPlugin — DECLARES_PROPERTY → messenger.proto.migration.plugin.MigrationPlugin.contacts (Runtime property descriptor)
- messenger.proto.migration.plugin.MigrationPlugin — DECLARES_PROPERTY → messenger.proto.migration.plugin.MigrationPlugin.messages (Runtime property descriptor)
- messenger.proto.migration.plugin.MigrationPlugin — INHERITS → messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.proto.migration.plugin.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.migration.plugin — IMPORTS → messenger.proto.migration.contacts (Runtime module namespace reference)
- messenger.proto.migration.plugin — IMPORTS → messenger.proto.migration.messages (Runtime module namespace reference)
- messenger.proto.migration.plugin — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:27Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 22 relationships.
