# messenger.gui.Scaleform.channels.bw_chat2 runtime API

- Module: messenger.gui.Scaleform.channels.bw_chat2
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:10Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.channels.bw_chat2

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleControllersFactory", 
    "LobbyControllersFactory", 
    "absolute_import", 
    "battle_controllers", 
    "factories", 
    "lobby_controllers"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.BattleControllersFactory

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

### messenger.gui.Scaleform.channels.bw_chat2.BattleControllersFactory.factory

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.BattleControllersFactory"
}

### messenger.gui.Scaleform.channels.bw_chat2.BattleControllersFactory.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.BattleControllersFactory"
}

### messenger.gui.Scaleform.channels.bw_chat2.LobbyControllersFactory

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

### messenger.gui.Scaleform.channels.bw_chat2.LobbyControllersFactory.factory

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.LobbyControllersFactory"
}

### messenger.gui.Scaleform.channels.bw_chat2.LobbyControllersFactory.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.LobbyControllersFactory"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.gui.Scaleform.channels.bw_chat2.BattleControllersFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.BattleControllersFactory.factory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.BattleControllersFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.BattleControllersFactory.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.BattleControllersFactory — INHERITS → messenger.gui.interfaces.IControllerFactory (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.LobbyControllersFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.LobbyControllersFactory.factory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.LobbyControllersFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.LobbyControllersFactory.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.LobbyControllersFactory — INHERITS → messenger.gui.interfaces.IControllerFactory (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2 — IMPORTS → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw_chat2 — IMPORTS → messenger.gui.Scaleform.channels.bw_chat2.factories (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw_chat2 — IMPORTS → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:10Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 9 relationships.
