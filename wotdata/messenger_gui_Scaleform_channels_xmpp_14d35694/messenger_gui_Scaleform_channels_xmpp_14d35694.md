# messenger.gui.Scaleform.channels.xmpp runtime API

- Module: messenger.gui.Scaleform.channels.xmpp
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:32Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.channels.xmpp

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LobbyControllersFactory", 
    "absolute_import", 
    "factories", 
    "lobby_controllers"
  ]
}

### messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "channelsStorage", 
    "factory", 
    "init"
  ], 
  "bases": [
    "messenger.gui.interfaces.IControllerFactory"
  ]
}

### messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory.factory

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/factories.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/factories.py", 
    "first_line": 13, 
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

- messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory.factory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory — INHERITS → messenger.gui.interfaces.IControllerFactory (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp — IMPORTS → messenger.gui.Scaleform.channels.xmpp.factories (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.xmpp — IMPORTS → messenger.gui.Scaleform.channels.xmpp.lobby_controllers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:32Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 5 relationships.
