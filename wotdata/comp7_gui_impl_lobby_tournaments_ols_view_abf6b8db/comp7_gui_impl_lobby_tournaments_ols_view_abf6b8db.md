# comp7.gui.impl.lobby.tournaments.ols_view runtime API

- Module: comp7.gui.impl.lobby.tournaments.ols_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:50Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.tournaments.ols_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "attribute_count": 6, 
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
  "attribute_count": 12, 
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
  "attribute_count": 8, 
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
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.OlsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tournaments/ols_view.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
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
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "matchModel", 
      "matchData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tournaments/tournament_view.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__fillModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tournaments/tournament_view.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__fillStreamingTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tournaments/tournament_view.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__fillTeamData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "teamModel", 
      "teamID", 
      "matchState", 
      "teamMatchScore"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tournaments/tournament_view.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__getOverviewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tournaments/tournament_view.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tournaments/tournament_view.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onGoToShop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tournaments/tournament_view.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tournaments/tournament_view.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onTournamentWGCGDataUpdated

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tournaments/tournament_view.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onWatchStreamOne

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tournaments/tournament_view.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onWatchStreamTwo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tournaments/tournament_view.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__pollServerTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tournaments/tournament_view.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__setUpdateCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tournaments/tournament_view.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__updateTournamentData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tournaments/tournament_view.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tournaments/tournament_view.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tournaments/tournament_view.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._getMatchStage

- Kind: method
- Signature: (self, matchData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "matchData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tournaments/tournament_view.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._onGoToTokenStore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tournaments/tournament_view.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tournaments/tournament_view.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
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

- 2026-12-17T11:57:50Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 26 relationships.
