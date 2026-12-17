# comp7.gui.impl.lobby.tournaments.tournament_view runtime API

- Module: comp7.gui.impl.lobby.tournaments.tournament_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:50Z
- Symbols: 145
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.tournaments.tournament_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "CallbackDelayer", 
    "IExternalLinksController", 
    "IIngameTournamentController", 
    "IngameTournamentBracketType", 
    "IngameTournamentLogoSize", 
    "IngameTournamentMatchState", 
    "IngameTournamentType", 
    "IngameTournamentUrlType", 
    "MatchModel", 
    "MatchStage", 
    "MatchState", 
    "ONE_MINUTE", 
    "OverviewState", 
    "PageState", 
    "Streaming", 
    "TeamModel", 
    "TournamentView", 
    "TournamentViewModel", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "fillViewModelsArray", 
    "getServerUTCTime", 
    "logging", 
    "random", 
    "showHangar", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "externalAllowed", 
    "getURL", 
    "open"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController.externalAllowed

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController.getURL

- Kind: method
- Signature: (self, name, params, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "params", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController.open

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "getCurrentShowmatch", 
    "getIsIntroSeen", 
    "getNextShowmatch", 
    "getOfferGiftsToken", 
    "getTokenStoreOpeningTime", 
    "getTournamentShowmatchPeriod", 
    "getTournamentState", 
    "isTournamentAvailable", 
    "onTournamentEntryPointUpdated", 
    "onTournamentWGCGDataUpdated", 
    "openOfferGifts", 
    "openShop", 
    "requestTournamentWGCGData", 
    "setIsIntroSeen"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getCurrentShowmatch

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getIsIntroSeen

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getNextShowmatch

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getOfferGiftsToken

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getTokenStoreOpeningTime

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getTournamentShowmatchPeriod

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getTournamentState

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.isTournamentAvailable

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.openOfferGifts

- Kind: method
- Signature: (self, tournamentType, overrideOnBackCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tournamentType", 
      "overrideOnBackCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.openShop

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.requestTournamentWGCGData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.setIsIntroSeen

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentBracketType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DE", 
    "RR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentLogoSize

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EXTRA_LARGE", 
    "LARGE", 
    "MEDIUM", 
    "SMALL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentMatchState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMPLETED", 
    "IN_LIVE", 
    "UPCOMING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentType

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

### comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentUrlType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DOUYIN", 
    "HUYA", 
    "TWITCH", 
    "YOUTUBE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getBestOf", 
    "getMatchStage", 
    "getMatchState", 
    "getPhase", 
    "getRound", 
    "getStartOfMatchTimestamp", 
    "getTeam1Type", 
    "getTeam2Type", 
    "setBestOf", 
    "setMatchStage", 
    "setMatchState", 
    "setPhase", 
    "setRound", 
    "setStartOfMatchTimestamp", 
    "team1", 
    "team2"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/match_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getBestOf

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/match_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getMatchStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/match_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getMatchState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/match_model.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getPhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/match_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getRound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/match_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getStartOfMatchTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/match_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getTeam1Type

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/match_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getTeam2Type

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/match_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setBestOf

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/match_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setMatchStage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/match_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setMatchState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/match_model.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setPhase

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/match_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setRound

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/match_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setStartOfMatchTimestamp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/match_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.team1

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel"
}

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.team2

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel"
}

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchStage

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

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMPLETED", 
    "LIVE", 
    "NOTSTARTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ONE_MINUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### comp7.gui.impl.lobby.tournaments.tournament_view.OverviewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ERROR", 
    "FINALRESULT", 
    "LIVE", 
    "SCHEDULE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.tournaments.tournament_view.PageState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CONTENT", 
    "LOADING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.tournaments.tournament_view.Streaming

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DOUYIN", 
    "HUYA", 
    "TWITCH", 
    "YOUTUBE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getLogosType", 
    "getPrize", 
    "getScore", 
    "getSharedPositionFrom", 
    "getSharedPositionTo", 
    "getTeamName", 
    "logos", 
    "setPrize", 
    "setScore", 
    "setSharedPositionFrom", 
    "setSharedPositionTo", 
    "setTeamName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/team_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getLogosType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/team_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getPrize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/team_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/team_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getSharedPositionFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/team_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getSharedPositionTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/team_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getTeamName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/team_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.logos

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel"
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.setPrize

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/team_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.setScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/team_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.setSharedPositionFrom

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/team_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.setSharedPositionTo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/team_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.setTeamName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/team_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView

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

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__fillMatchData

- Kind: method
- Signature: (self, matchModel, matchData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView", 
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

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__fillModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView", 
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

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__fillStreamingTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView", 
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

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__fillTeamData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView", 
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

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__getOverviewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView", 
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

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView", 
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

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onGoToShop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView", 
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

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView", 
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

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onTournamentWGCGDataUpdated

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView", 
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

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onWatchStreamOne

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView", 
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

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onWatchStreamTwo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView", 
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

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__pollServerTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView", 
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

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__setUpdateCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView", 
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

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__updateTournamentData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView", 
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

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView", 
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

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView", 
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

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._getMatchStage

- Kind: method
- Signature: (self, matchData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView", 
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

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._onGoToTokenStore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView", 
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

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView", 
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

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_initialize", 
    "getFundDistribution", 
    "getFundDistributionType", 
    "getIsDynamicPrizePool", 
    "getIsRefreshing", 
    "getLastPrizePoolUpdate", 
    "getOverviewState", 
    "getPageState", 
    "getPrizeFund", 
    "getSchedule", 
    "getScheduleType", 
    "getServerTimestamp", 
    "getStreamingWithDrops", 
    "getStreamingWithoutDrops", 
    "getTokenStoreAvailabilityTimestamp", 
    "onClose", 
    "onGoToShop", 
    "onGoToTokenStore", 
    "onRefresh", 
    "onWatchStreamingOne", 
    "onWatchStreamingTwo", 
    "pollServerTime", 
    "setFundDistribution", 
    "setIsDynamicPrizePool", 
    "setIsRefreshing", 
    "setLastPrizePoolUpdate", 
    "setOverviewState", 
    "setPageState", 
    "setPrizeFund", 
    "setSchedule", 
    "setServerTimestamp", 
    "setStreamingWithDrops", 
    "setStreamingWithoutDrops", 
    "setTokenStoreAvailabilityTimestamp"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getFundDistribution

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getFundDistributionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getIsDynamicPrizePool

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getIsRefreshing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getLastPrizePoolUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getOverviewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getPageState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getPrizeFund

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getSchedule

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getScheduleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getServerTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getStreamingWithDrops

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getStreamingWithoutDrops

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getTokenStoreAvailabilityTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setFundDistribution

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setIsDynamicPrizePool

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setIsRefreshing

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setLastPrizePoolUpdate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setOverviewState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setPageState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setPrizeFund

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setSchedule

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setServerTimestamp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setStreamingWithDrops

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setStreamingWithoutDrops

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setTokenStoreAvailabilityTimestamp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/tournament_view_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings"
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings"
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings"
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings"
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings"
}

### comp7.gui.impl.lobby.tournaments.tournament_view._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### comp7.gui.impl.lobby.tournaments.tournament_view.fillViewModelsArray

- Kind: function
- Signature: (viewModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "viewModels", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.getServerUTCTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tournaments.tournament_view.showHangar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 525, 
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

- comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer.delayCallback (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer.destroy (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer.stopCallback (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController.externalAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController.getURL (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController.open (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getCurrentShowmatch (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getIsIntroSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getNextShowmatch (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getOfferGiftsToken (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getTokenStoreOpeningTime (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getTournamentShowmatchPeriod (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getTournamentState (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.isTournamentAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.openOfferGifts (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.openShop (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.requestTournamentWGCGData (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.setIsIntroSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentBracketType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentLogoSize — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentMatchState — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentUrlType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getBestOf (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getMatchStage (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getMatchState (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getPhase (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getRound (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getStartOfMatchTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getTeam1Type (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getTeam2Type (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setBestOf (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setMatchStage (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setMatchState (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setPhase (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setRound (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setStartOfMatchTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.team1 (Runtime property descriptor)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.team2 (Runtime property descriptor)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchStage — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchState — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.OverviewState — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.PageState — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.Streaming — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getLogosType (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getPrize (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getScore (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getSharedPositionFrom (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getSharedPositionTo (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getTeamName (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.setPrize (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.setScore (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.setSharedPositionFrom (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.setSharedPositionTo (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.setTeamName (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.logos (Runtime property descriptor)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getFundDistribution (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getFundDistributionType (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getIsDynamicPrizePool (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getIsRefreshing (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getLastPrizePoolUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getOverviewState (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getPageState (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getPrizeFund (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getSchedule (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getScheduleType (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getServerTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getStreamingWithDrops (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getStreamingWithoutDrops (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getTokenStoreAvailabilityTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setFundDistribution (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setIsDynamicPrizePool (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setIsRefreshing (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setLastPrizePoolUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setOverviewState (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setPageState (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setPrizeFund (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setSchedule (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setServerTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setStreamingWithDrops (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setStreamingWithoutDrops (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setTokenStoreAvailabilityTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__fillMatchData (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__fillModelData (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__fillStreamingTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__fillTeamData (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__getOverviewState (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onGoToShop (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onRefresh (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onTournamentWGCGDataUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onWatchStreamOne (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onWatchStreamTwo (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__pollServerTime (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__setUpdateCallback (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__updateTournamentData (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._getMatchStage (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._onGoToTokenStore (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView — DECLARES_PROPERTY → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewFlags — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.ViewFlags.getViewType (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createPopOver (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings — DECLARES_METHOD → comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.flags (Runtime property descriptor)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.layoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.model (Runtime property descriptor)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.proxy (Runtime property descriptor)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.tournaments.tournament_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.tournaments.tournament_view — IMPORTS → logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.tournaments.tournament_view — IMPORTS → random (Runtime module namespace reference)
- comp7.gui.impl.lobby.tournaments.tournament_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:50Z | runtime_introspection | Read-only REPL inventory: 145 symbols and 146 relationships.
