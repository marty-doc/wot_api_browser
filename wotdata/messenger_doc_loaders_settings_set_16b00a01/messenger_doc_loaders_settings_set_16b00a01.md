# messenger.doc_loaders.settings_set runtime API

- Module: messenger.doc_loaders.settings_set
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:03Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### messenger.doc_loaders.settings_set

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BATTLE_CHANNEL", 
    "_BATTLE_ITEM_READERS", 
    "_BATTLE_SET_READERS", 
    "_LOBBY_ITEM_READERS", 
    "_LOBBY_SET_READERS", 
    "_ReceiverInBattle", 
    "_SETTINGS_LOADERS", 
    "_readBattleMessageLifeCycle", 
    "_readLobbyColors", 
    "_readReceiverValue", 
    "_readReceivers", 
    "_readServiceChannel", 
    "_readSet", 
    "_readSettings", 
    "_xml_helpers", 
    "absolute_import", 
    "load", 
    "namedtuple"
  ]
}

### messenger.doc_loaders.settings_set.BATTLE_CHANNEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "NAMES", 
    "REQUIRED", 
    "SQUAD", 
    "TEAM", 
    "_ITEM", 
    "isInitialized"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.doc_loaders.settings_set.BATTLE_CHANNEL.isInitialized

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.settings_set.BATTLE_CHANNEL"
}

### messenger.doc_loaders.settings_set._ReceiverInBattle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ReceiverInBattle(name, label, modifiers, bwModifiers, order)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bwModifiers", 
    "label", 
    "modifiers", 
    "name", 
    "order"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.doc_loaders.settings_set._ReceiverInBattle._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.settings_set._ReceiverInBattle"
}

### messenger.doc_loaders.settings_set._ReceiverInBattle._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ReceiverInBattle object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.settings_set._ReceiverInBattle"
}

### messenger.doc_loaders.settings_set._ReceiverInBattle._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ReceiverInBattle object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.settings_set._ReceiverInBattle"
}

### messenger.doc_loaders.settings_set._ReceiverInBattle.bwModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.doc_loaders.settings_set._ReceiverInBattle"
}

### messenger.doc_loaders.settings_set._ReceiverInBattle.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.doc_loaders.settings_set._ReceiverInBattle"
}

### messenger.doc_loaders.settings_set._ReceiverInBattle.modifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.doc_loaders.settings_set._ReceiverInBattle"
}

### messenger.doc_loaders.settings_set._ReceiverInBattle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.doc_loaders.settings_set._ReceiverInBattle"
}

### messenger.doc_loaders.settings_set._ReceiverInBattle.order

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.doc_loaders.settings_set._ReceiverInBattle"
}

### messenger.doc_loaders.settings_set._readBattleMessageLifeCycle

- Kind: function
- Signature: (xmlCtx, section, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders.settings_set._readLobbyColors

- Kind: function
- Signature: (xmlCtx, section, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders.settings_set._readReceiverValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders.settings_set._readReceivers

- Kind: function
- Signature: (xmlCtx, section, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders.settings_set._readServiceChannel

- Kind: function
- Signature: (xmlCtx, section, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders.settings_set._readSet

- Kind: function
- Signature: (xmlCtx, section, _, readers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders.settings_set._readSettings

- Kind: function
- Signature: (xmlCtx, section, settings, setReaders, itemReaders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders.settings_set.load

- Kind: function
- Signature: (xmlCtx, section, messengerSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders.settings_set.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.doc_loaders.settings_set.BATTLE_CHANNEL — DECLARES_METHOD → messenger.doc_loaders.settings_set.BATTLE_CHANNEL.isInitialized (Runtime class dictionary)
- messenger.doc_loaders.settings_set.BATTLE_CHANNEL — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.doc_loaders.settings_set._ReceiverInBattle — DECLARES_METHOD → messenger.doc_loaders.settings_set._ReceiverInBattle._asdict (Runtime class dictionary)
- messenger.doc_loaders.settings_set._ReceiverInBattle — DECLARES_METHOD → messenger.doc_loaders.settings_set._ReceiverInBattle._make (Runtime class dictionary)
- messenger.doc_loaders.settings_set._ReceiverInBattle — DECLARES_METHOD → messenger.doc_loaders.settings_set._ReceiverInBattle._replace (Runtime class dictionary)
- messenger.doc_loaders.settings_set._ReceiverInBattle — DECLARES_PROPERTY → messenger.doc_loaders.settings_set._ReceiverInBattle.bwModifiers (Runtime property descriptor)
- messenger.doc_loaders.settings_set._ReceiverInBattle — DECLARES_PROPERTY → messenger.doc_loaders.settings_set._ReceiverInBattle.label (Runtime property descriptor)
- messenger.doc_loaders.settings_set._ReceiverInBattle — DECLARES_PROPERTY → messenger.doc_loaders.settings_set._ReceiverInBattle.modifiers (Runtime property descriptor)
- messenger.doc_loaders.settings_set._ReceiverInBattle — DECLARES_PROPERTY → messenger.doc_loaders.settings_set._ReceiverInBattle.name (Runtime property descriptor)
- messenger.doc_loaders.settings_set._ReceiverInBattle — DECLARES_PROPERTY → messenger.doc_loaders.settings_set._ReceiverInBattle.order (Runtime property descriptor)
- messenger.doc_loaders.settings_set._ReceiverInBattle — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.doc_loaders.settings_set — IMPORTS → messenger.doc_loaders._xml_helpers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:03Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 12 relationships.
