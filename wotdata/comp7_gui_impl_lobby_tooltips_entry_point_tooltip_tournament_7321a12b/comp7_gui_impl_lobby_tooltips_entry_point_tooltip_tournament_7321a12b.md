# comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament runtime API

- Module: comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:57Z
- Symbols: 62
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "Comp7TournamentEntryPointTooltip", 
    "IIngameTournamentController", 
    "IngameTournamentState", 
    "R", 
    "TournamentEntryPointTooltipModel", 
    "TournamentName", 
    "TournamentState", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "getServerUTCTime", 
    "round_py2_style_int", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Comp7TournamentEntryPointTooltip__ingameTournamentController", 
    "_Comp7TournamentEntryPointTooltip__tournamentStateTooltipStateMap", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_onStatusTick", 
    "_onStatusUpdated", 
    "_updateState", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip._onStatusTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip._onStatusUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip._updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getCurrentShowmatch

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getIsIntroSeen

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getNextShowmatch

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getOfferGiftsToken

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getTokenStoreOpeningTime

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getTournamentShowmatchPeriod

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getTournamentState

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.isTournamentAvailable

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.openOfferGifts

- Kind: method
- Signature: (self, tournamentType, overrideOnBackCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.openShop

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.requestTournamentWGCGData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.setIsIntroSeen

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IngameTournamentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BETWEEN_SHOWMATCHES", 
    "FINISHED", 
    "INTRO", 
    "IN_PROGRESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getEndTimestamp", 
    "getStartTimestamp", 
    "getState", 
    "getTimeLeftUntilLiveMatch", 
    "getTimeLeftUntilNextShowMatchDay", 
    "getTournamentName", 
    "setEndTimestamp", 
    "setStartTimestamp", 
    "setState", 
    "setTimeLeftUntilLiveMatch", 
    "setTimeLeftUntilNextShowMatchDay", 
    "setTournamentName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getStartTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getTimeLeftUntilLiveMatch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getTimeLeftUntilNextShowMatchDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getTournamentName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setEndTimestamp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setStartTimestamp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setTimeLeftUntilLiveMatch

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setTimeLeftUntilNextShowMatchDay

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setTournamentName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentName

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

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BETWEENSHOWMATCHES", 
    "FINISHED", 
    "LIVE", 
    "STARTINGSOON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.getServerUTCTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.round_py2_style_int

- Kind: function
- Signature: (number)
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

- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip._onStatusTick (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip._onStatusUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip._updateState (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getCurrentShowmatch (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getIsIntroSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getNextShowmatch (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getOfferGiftsToken (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getTokenStoreOpeningTime (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getTournamentShowmatchPeriod (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getTournamentState (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.isTournamentAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.openOfferGifts (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.openShop (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.requestTournamentWGCGData (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.setIsIntroSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IngameTournamentState — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getEndTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getStartTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getState (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getTimeLeftUntilLiveMatch (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getTimeLeftUntilNextShowMatchDay (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getTournamentName (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setEndTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setStartTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setState (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setTimeLeftUntilLiveMatch (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setTimeLeftUntilNextShowMatchDay (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setTournamentName (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentName — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentState — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createPopOver (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.flags (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.layoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.model (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.proxy (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:07Z | runtime_introspection | Read-only REPL inventory: 62 symbols and 63 relationships.
