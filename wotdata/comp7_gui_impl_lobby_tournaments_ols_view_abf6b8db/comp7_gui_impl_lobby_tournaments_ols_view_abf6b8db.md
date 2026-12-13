# comp7.gui.impl.lobby.tournaments.ols_view runtime API

- Module: comp7.gui.impl.lobby.tournaments.ols_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:08Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.tournaments.ols_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "IngameTournamentType", 
    "MatchStage", 
    "OlsView", 
    "R", 
    "TournamentView", 
    "absolute_import", 
    "event_dispatcher"
  ]
}

### comp7.gui.impl.lobby.tournaments.ols_view.IngameTournamentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "OLS", 
    "WCI", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.tournaments.ols_view.MatchStage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "GRANDFINALS", 
    "LBFINALS", 
    "LBROUND1", 
    "LBROUND2", 
    "LBSEMIFINALS", 
    "ROUNDROBIN", 
    "UBFINALS", 
    "UBSEMIFINALS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.tournaments.ols_view.OlsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_MATCH_ROUND_TO_MATCH_STAGE", 
    "_TOURNAMENT_TYPE", 
    "_TOURNAMENT_VIEW", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onGoToTokenStore"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
  ]
}

### comp7.gui.impl.lobby.tournaments.ols_view.OlsView._onGoToTokenStore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.OlsView"
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "_INGAME_TOURNAMENT_MATCH_STATE_TO_UI_STATE", 
    "_MATCH_ROUND_TO_MATCH_STAGE", 
    "_TIMER_UPDATE_RANDOM_DELTA", 
    "_TOURNAMENT_TYPE", 
    "_TOURNAMENT_VIEW", 
    "_TournamentView__BRACKET_TYPE_TO_MATCH_STAGE", 
    "_TournamentView__externalLinksCtrl", 
    "_TournamentView__fillMatchData", 
    "_TournamentView__fillModelData", 
    "_TournamentView__fillStreamingTypes", 
    "_TournamentView__fillTeamData", 
    "_TournamentView__getOverviewState", 
    "_TournamentView__onClose", 
    "_TournamentView__onGoToShop", 
    "_TournamentView__onRefresh", 
    "_TournamentView__onTournamentWGCGDataUpdated", 
    "_TournamentView__onWatchStreamOne", 
    "_TournamentView__onWatchStreamTwo", 
    "_TournamentView__pollServerTime", 
    "_TournamentView__setUpdateCallback", 
    "_TournamentView__tournamentController", 
    "_TournamentView__updateTournamentData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getMatchStage", 
    "_onGoToTokenStore", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__fillMatchData

- Kind: method
- Signature: (self, matchModel, matchData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__fillModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__fillStreamingTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__fillTeamData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__getOverviewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onGoToShop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onTournamentWGCGDataUpdated

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onWatchStreamOne

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onWatchStreamTwo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__pollServerTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__setUpdateCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__updateTournamentData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._getMatchStage

- Kind: method
- Signature: (self, matchData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._onGoToTokenStore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.impl.lobby.tournaments.ols_view.IngameTournamentType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.ols_view.MatchStage — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.ols_view.OlsView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.ols_view.OlsView._onGoToTokenStore (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.OlsView — INHERITS → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__fillMatchData (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__fillModelData (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__fillStreamingTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__fillTeamData (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__getOverviewState (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onGoToShop (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onRefresh (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onTournamentWGCGDataUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onWatchStreamOne (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onWatchStreamTwo (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__pollServerTime (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__setUpdateCallback (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__updateTournamentData (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._getMatchStage (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._onGoToTokenStore (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView — DECLARES_PROPERTY → comp7.gui.impl.lobby.tournaments.ols_view.TournamentView.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.ols_view — IMPORTS → comp7.gui.shared.event_dispatcher (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:08Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 26 relationships.
