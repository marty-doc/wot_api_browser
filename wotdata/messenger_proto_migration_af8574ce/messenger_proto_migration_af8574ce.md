# messenger.proto.migration runtime API

- Module: messenger.proto.migration
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:26Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### messenger.proto.migration

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "MigrationPlugin", 
    "MigrationServerSettings", 
    "absolute_import", 
    "contacts", 
    "messages", 
    "plugin", 
    "proxy"
  ]
}

### messenger.proto.migration.MigrationPlugin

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

### messenger.proto.migration.MigrationPlugin._MigrationPlugin__onPluginConnected

- Kind: method
- Signature: (self, protoType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.MigrationPlugin"
}

### messenger.proto.migration.MigrationPlugin._MigrationPlugin__onPluginDisconnected

- Kind: method
- Signature: (self, protoType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.MigrationPlugin"
}

### messenger.proto.migration.MigrationPlugin.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.MigrationPlugin"
}

### messenger.proto.migration.MigrationPlugin.connect

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.MigrationPlugin"
}

### messenger.proto.migration.MigrationPlugin.contacts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.migration.MigrationPlugin"
}

### messenger.proto.migration.MigrationPlugin.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.MigrationPlugin"
}

### messenger.proto.migration.MigrationPlugin.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.MigrationPlugin"
}

### messenger.proto.migration.MigrationPlugin.messages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.migration.MigrationPlugin"
}

### messenger.proto.migration.MigrationServerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isEnabled"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoSettings"
  ]
}

### messenger.proto.migration.MigrationServerSettings.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.MigrationServerSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.migration.MigrationPlugin — DECLARES_METHOD → messenger.proto.migration.MigrationPlugin._MigrationPlugin__onPluginConnected (Runtime class dictionary)
- messenger.proto.migration.MigrationPlugin — DECLARES_METHOD → messenger.proto.migration.MigrationPlugin._MigrationPlugin__onPluginDisconnected (Runtime class dictionary)
- messenger.proto.migration.MigrationPlugin — DECLARES_METHOD → messenger.proto.migration.MigrationPlugin.clear (Runtime class dictionary)
- messenger.proto.migration.MigrationPlugin — DECLARES_METHOD → messenger.proto.migration.MigrationPlugin.connect (Runtime class dictionary)
- messenger.proto.migration.MigrationPlugin — DECLARES_METHOD → messenger.proto.migration.MigrationPlugin.disconnect (Runtime class dictionary)
- messenger.proto.migration.MigrationPlugin — DECLARES_METHOD → messenger.proto.migration.MigrationPlugin.isConnected (Runtime class dictionary)
- messenger.proto.migration.MigrationPlugin — DECLARES_PROPERTY → messenger.proto.migration.MigrationPlugin.contacts (Runtime property descriptor)
- messenger.proto.migration.MigrationPlugin — DECLARES_PROPERTY → messenger.proto.migration.MigrationPlugin.messages (Runtime property descriptor)
- messenger.proto.migration.MigrationPlugin — INHERITS → messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.proto.migration.MigrationServerSettings — DECLARES_METHOD → messenger.proto.migration.MigrationServerSettings.isEnabled (Runtime class dictionary)
- messenger.proto.migration.MigrationServerSettings — INHERITS → messenger.proto.interfaces.IProtoSettings (Runtime class __bases__)
- messenger.proto.migration — IMPORTS → messenger.proto.migration.contacts (Runtime module namespace reference)
- messenger.proto.migration — IMPORTS → messenger.proto.migration.messages (Runtime module namespace reference)
- messenger.proto.migration — IMPORTS → messenger.proto.migration.plugin (Runtime module namespace reference)
- messenger.proto.migration — IMPORTS → messenger.proto.migration.proxy (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:26Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 15 relationships.
