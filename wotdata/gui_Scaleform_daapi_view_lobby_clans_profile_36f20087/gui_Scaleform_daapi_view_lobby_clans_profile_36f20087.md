# gui.Scaleform.daapi.view.lobby.clans.profile runtime API

- Module: gui.Scaleform.daapi.view.lobby.clans.profile
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:44Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.clans.profile

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ClanProfileBaseView", 
    "ClanProfileGlobalMapInfoView", 
    "ClanProfileGlobalMapPromoView", 
    "ClanProfileGlobalMapView", 
    "ClanProfileMainWindow", 
    "ClanProfilePersonnelView", 
    "ClanProfileStrongholdsView", 
    "ClanProfileSummaryView", 
    "ClanProfileTableStatisticsView", 
    "MAX_MEMBERS_IN_CLAN", 
    "R", 
    "absolute_import", 
    "backport", 
    "clan_statistics_vos", 
    "getArenaGeometryName", 
    "getI18ArenaById"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.MAX_MEMBERS_IN_CLAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.getArenaGeometryName

- Kind: function
- Signature: (arenaTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.getI18ArenaById

- Kind: function
- Signature: (arenaId)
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

- gui.Scaleform.daapi.view.lobby.clans.profile — IMPORTS → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileBaseView (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile — IMPORTS → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapInfoView (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile — IMPORTS → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapPromoView (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile — IMPORTS → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile — IMPORTS → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile — IMPORTS → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile — IMPORTS → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileStrongholdsView (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile — IMPORTS → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile — IMPORTS → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile — IMPORTS → gui.Scaleform.daapi.view.lobby.clans.profile.clan_statistics_vos (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:44Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 11 relationships.
