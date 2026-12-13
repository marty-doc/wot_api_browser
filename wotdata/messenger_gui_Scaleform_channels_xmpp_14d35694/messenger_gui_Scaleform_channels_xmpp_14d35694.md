# messenger.gui.Scaleform.channels.xmpp runtime API

- Module: messenger.gui.Scaleform.channels.xmpp
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:11Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.channels.xmpp

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "attribute_count": 5, 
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
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory"
}

### messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory"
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

- 2026-12-13T12:34:11Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 5 relationships.
