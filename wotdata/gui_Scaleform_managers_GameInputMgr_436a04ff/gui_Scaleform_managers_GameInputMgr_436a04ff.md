# gui.Scaleform.managers.GameInputMgr runtime API

- Module: gui.Scaleform.managers.GameInputMgr
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:42Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.Scaleform.managers.GameInputMgr

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "CommandMapping", 
    "Event", 
    "GameInputManagerMeta", 
    "GameInputMgr", 
    "Keys", 
    "LOG_DEBUG", 
    "PROTO_TYPE", 
    "_KEY_DOWN", 
    "_KEY_ESCAPE", 
    "_KEY_UP", 
    "absolute_import", 
    "getScaleformKey", 
    "proto_getter", 
    "typing"
  ]
}

### gui.Scaleform.managers.GameInputMgr.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.Scaleform.managers.GameInputMgr.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.Event"
}

### gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_addKeyHandlerS", 
    "as_clearKeyHandlerS", 
    "handleGlobalKeyEvent"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta.as_addKeyHandlerS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta"
}

### gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta.as_clearKeyHandlerS

- Kind: method
- Signature: (self, keyCode, eventType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta"
}

### gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta.handleGlobalKeyEvent

- Kind: method
- Signature: (self, keyCode, eventType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta"
}

### gui.Scaleform.managers.GameInputMgr.GameInputMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_clearChatKeyHandlers", 
    "_dispose", 
    "_getCurrentChatKey", 
    "_populate", 
    "_setupChatKeyHandlers", 
    "addEscapeListener", 
    "bwProto", 
    "handleGlobalKeyEvent", 
    "removeEscapeListener", 
    "updateChatKeyHandlers"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.GameInputManagerMeta.GameInputManagerMeta"
  ]
}

### gui.Scaleform.managers.GameInputMgr.GameInputMgr._clearChatKeyHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputMgr"
}

### gui.Scaleform.managers.GameInputMgr.GameInputMgr._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputMgr"
}

### gui.Scaleform.managers.GameInputMgr.GameInputMgr._getCurrentChatKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputMgr"
}

### gui.Scaleform.managers.GameInputMgr.GameInputMgr._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputMgr"
}

### gui.Scaleform.managers.GameInputMgr.GameInputMgr._setupChatKeyHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputMgr"
}

### gui.Scaleform.managers.GameInputMgr.GameInputMgr.addEscapeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputMgr"
}

### gui.Scaleform.managers.GameInputMgr.GameInputMgr.handleGlobalKeyEvent

- Kind: method
- Signature: (self, keyCode, eventType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputMgr"
}

### gui.Scaleform.managers.GameInputMgr.GameInputMgr.removeEscapeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputMgr"
}

### gui.Scaleform.managers.GameInputMgr.GameInputMgr.updateChatKeyHandlers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputMgr"
}

### gui.Scaleform.managers.GameInputMgr.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.managers.GameInputMgr.PROTO_TYPE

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

### gui.Scaleform.managers.GameInputMgr._KEY_DOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.managers.GameInputMgr._KEY_ESCAPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.managers.GameInputMgr._KEY_UP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.managers.GameInputMgr.getScaleformKey

- Kind: function
- Signature: (bigworldKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.managers.GameInputMgr.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### gui.Scaleform.managers.GameInputMgr.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.proto_getter"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.managers.GameInputMgr.Event — DECLARES_METHOD → gui.Scaleform.managers.GameInputMgr.Event.clear (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta — DECLARES_METHOD → gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta.as_addKeyHandlerS (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta — DECLARES_METHOD → gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta.as_clearKeyHandlerS (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta — DECLARES_METHOD → gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta.handleGlobalKeyEvent (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.managers.GameInputMgr.GameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.GameInputMgr.GameInputMgr._clearChatKeyHandlers (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.GameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.GameInputMgr.GameInputMgr._dispose (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.GameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.GameInputMgr.GameInputMgr._getCurrentChatKey (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.GameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.GameInputMgr.GameInputMgr._populate (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.GameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.GameInputMgr.GameInputMgr._setupChatKeyHandlers (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.GameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.GameInputMgr.GameInputMgr.addEscapeListener (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.GameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.GameInputMgr.GameInputMgr.handleGlobalKeyEvent (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.GameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.GameInputMgr.GameInputMgr.removeEscapeListener (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.GameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.GameInputMgr.GameInputMgr.updateChatKeyHandlers (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.GameInputMgr — INHERITS → gui.Scaleform.framework.entities.abstract.GameInputManagerMeta.GameInputManagerMeta (Runtime class __bases__)
- gui.Scaleform.managers.GameInputMgr.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.GameInputMgr.proto_getter — DECLARES_METHOD → gui.Scaleform.managers.GameInputMgr.proto_getter.get (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.Scaleform.managers.GameInputMgr — IMPORTS → CommandMapping (Runtime module namespace reference)
- gui.Scaleform.managers.GameInputMgr — IMPORTS → Keys (Runtime module namespace reference)
- gui.Scaleform.managers.GameInputMgr — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:42Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 22 relationships.
