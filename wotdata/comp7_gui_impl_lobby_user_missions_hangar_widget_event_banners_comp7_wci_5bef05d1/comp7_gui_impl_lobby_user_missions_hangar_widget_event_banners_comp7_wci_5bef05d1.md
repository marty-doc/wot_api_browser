# comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point runtime API

- Module: comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:52Z
- Symbols: 89
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COMP7_HANGAR_ALIASES", 
    "Comp7TournamentEventBanner", 
    "Comp7WCIEntryPoint", 
    "FUNCTIONAL_FLAG", 
    "IComp7Controller", 
    "IngameTournamentType", 
    "absolute_import", 
    "comp7_events"
  ]
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.COMP7_HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COMP7_BATTLE_RESULTS", 
    "COMP7_CONFIGURABLE_VEHICLE_PREVIEW", 
    "COMP7_LOBBY_HANGAR", 
    "COMP7_OLS_ENTRY_POINT", 
    "COMP7_PRIME_TIME_ALIAS", 
    "COMP7_STYLE_PREVIEW", 
    "COMP7_TANK_CAROUSEL", 
    "COMP7_WCI_ENTRY_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_BORDER_COLOR", 
    "_Comp7TournamentEventBanner__onTournamentEntryPointUpdated", 
    "_Comp7TournamentEventBanner__tournamentController", 
    "_Comp7TournamentEventBanner__tournamentStateBannerStateMap", 
    "_Comp7TournamentEventBanner__tournamentStateDescriptionMap", 
    "_Comp7TournamentEventBanner__updateEntryPointData", 
    "_Comp7TournamentEventBanner__updateTimerValue", 
    "_TOURNAMENT_TYPE", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "eventEndDate", 
    "eventStartDate", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "isTournamentEntryPointAvailable", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "prbEntity", 
    "prepare", 
    "showTimerBeforeEventEnd", 
    "timerText", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner._Comp7TournamentEventBanner__onTournamentEntryPointUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/user_missions/hangar_widget/event_banners/comp7_tournament_event_banner.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner._Comp7TournamentEventBanner__updateEntryPointData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/user_missions/hangar_widget/event_banners/comp7_tournament_event_banner.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner._Comp7TournamentEventBanner__updateTimerValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/user_missions/hangar_widget/event_banners/comp7_tournament_event_banner.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/user_missions/hangar_widget/event_banners/comp7_tournament_event_banner.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.isTournamentEntryPointAvailable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/user_missions/hangar_widget/event_banners/comp7_tournament_event_banner.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/user_missions/hangar_widget/event_banners/comp7_tournament_event_banner.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/user_missions/hangar_widget/event_banners/comp7_tournament_event_banner.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/user_missions/hangar_widget/event_banners/comp7_tournament_event_banner.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

classmethod(function) -> method

Convert a function to be a class method.

A class method receives the class as implicit first argument,
just like an instance method receives the instance.
To declare a class method, use this idiom:

  class C:
      @classmethod
      def f(cls, arg1, arg2, ...):
          ...

It can be called either on the class (e.g. C.f()) or on an instance
(e.g. C().f()).  The instance is ignored except for its class.
If a class method is called for a derived class, the derived class
object is passed as the implied first argument.

Class methods are different than C++ or Java static methods.
If you want those, see the staticmethod builtin.

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/user_missions/hangar_widget/event_banners/comp7_tournament_event_banner.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.showTimerBeforeEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.timerText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7WCIEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "NAME", 
    "_Comp7WCIEntryPoint__isRandomPrbActive", 
    "_TOURNAMENT_TYPE", 
    "isTournamentEntryPointAvailable", 
    "onClick"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
  ]
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7WCIEntryPoint._Comp7WCIEntryPoint__isRandomPrbActive

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7WCIEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/user_missions/hangar_widget/event_banners/comp7_wci_entry_point.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7WCIEntryPoint.isTournamentEntryPointAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7WCIEntryPoint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "comp7Ctrl"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/user_missions/hangar_widget/event_banners/comp7_wci_entry_point.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7WCIEntryPoint.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7WCIEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/user_missions/hangar_widget/event_banners/comp7_wci_entry_point.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "retryTimes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IngameTournamentType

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.COMP7_HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner._Comp7TournamentEventBanner__onTournamentEntryPointUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner._Comp7TournamentEventBanner__updateEntryPointData (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner._Comp7TournamentEventBanner__updateTimerValue (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.isTournamentEntryPointAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.onAppear (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.onClick (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.onDisappear (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.prepare (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.bannerState (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.borderColor (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.eventEndDate (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.eventStartDate (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.inProgressDescription (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.introDescription (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.isMode (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.prbEntity (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.timerText (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner.timerValue (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7TournamentEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7WCIEntryPoint — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7WCIEntryPoint._Comp7WCIEntryPoint__isRandomPrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7WCIEntryPoint — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7WCIEntryPoint.isTournamentEntryPointAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7WCIEntryPoint — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7WCIEntryPoint.onClick (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.Comp7WCIEntryPoint — INHERITS → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point.IngameTournamentType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_wci_entry_point — IMPORTS → comp7.gui.shared.event_dispatcher (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:52Z | runtime_introspection | Read-only REPL inventory: 89 symbols and 91 relationships.
