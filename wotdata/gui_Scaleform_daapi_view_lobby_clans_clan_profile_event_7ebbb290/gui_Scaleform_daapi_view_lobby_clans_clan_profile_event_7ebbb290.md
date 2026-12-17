# gui.Scaleform.daapi.view.lobby.clans.clan_profile_event runtime API

- Module: gui.Scaleform.daapi.view.lobby.clans.clan_profile_event
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:30:10Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.clans.clan_profile_event

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ClanProfileEvent", 
    "SharedEvent", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.clan_profile_event.ClanProfileEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "CLOSE_CLAN_PROFILE"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.clan_profile_event.SharedEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.clans.clan_profile_event.ClanProfileEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.clan_profile_event.SharedEvent — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:30:10Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
