# comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner runtime API

- Module: comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:51Z
- Symbols: 78
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CallbackDelayer", 
    "Comp7TournamentEntryPointTooltip", 
    "Comp7TournamentEventBanner", 
    "EventBannerState", 
    "EventBannersContainer", 
    "IIngameTournamentController", 
    "IngameTournamentState", 
    "IngameTournamentType", 
    "ONE_MINUTE", 
    "R", 
    "StandardEventBanner", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getCurrentLocalServerTimestamp", 
    "prbEntityProperty"
  ]
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer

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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/entry_point_tooltip_tournament.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/entry_point_tooltip_tournament.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip._onStatusTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/entry_point_tooltip_tournament.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip._onStatusUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/entry_point_tooltip_tournament.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip._updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/entry_point_tooltip_tournament.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner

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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner._Comp7TournamentEventBanner__onTournamentEntryPointUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner._Comp7TournamentEventBanner__updateEntryPointData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner._Comp7TournamentEventBanner__updateTimerValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.isTournamentEntryPointAvailable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.prbEntity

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
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.showTimerBeforeEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.timerText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ANNOUNCE", 
    "FINISHED", 
    "INACTIVE", 
    "INTRO", 
    "IN_PROGRESS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/constants/event_banner_state.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_instance", 
    "events", 
    "getEventBanner", 
    "registerEventBanner", 
    "startPersistentListening", 
    "unregisterEventBanner"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventBannerCls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventBannerCls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController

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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getCurrentShowmatch

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getIsIntroSeen

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getNextShowmatch

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getOfferGiftsToken

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getTokenStoreOpeningTime

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getTournamentShowmatchPeriod

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getTournamentState

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.isTournamentAvailable

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.openOfferGifts

- Kind: method
- Signature: (self, tournamentType, overrideOnBackCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.openShop

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.requestTournamentWGCGData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.setIsIntroSeen

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IngameTournamentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IngameTournamentType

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

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.ONE_MINUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "bannerState", 
    "borderColor", 
    "eventEndDate", 
    "eventStartDate", 
    "fillModel", 
    "hasRewards", 
    "iconsPath", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "playAppearAnim", 
    "timerText", 
    "timerValue", 
    "title", 
    "videosPath"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner"
  ]
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/standard_event_banner.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.hasRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.iconsPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.timerText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.videosPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.getCurrentLocalServerTimestamp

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
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.prbEntityProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer.delayCallback (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer.destroy (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer.stopCallback (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip._onStatusTick (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip._onStatusUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip._updateState (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner._Comp7TournamentEventBanner__onTournamentEntryPointUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner._Comp7TournamentEventBanner__updateEntryPointData (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner._Comp7TournamentEventBanner__updateTimerValue (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.isTournamentEntryPointAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.onAppear (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.onClick (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.onDisappear (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.prepare (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.bannerState (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.borderColor (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.eventEndDate (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.eventStartDate (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.inProgressDescription (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.introDescription (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.isMode (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.prbEntity (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.timerText (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.timerValue (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannerState — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannerState._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer.events (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getCurrentShowmatch (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getIsIntroSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getNextShowmatch (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getOfferGiftsToken (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getTokenStoreOpeningTime (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getTournamentShowmatchPeriod (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getTournamentState (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.isTournamentAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.openOfferGifts (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.openShop (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.requestTournamentWGCGData (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.setIsIntroSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IngameTournamentState — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IngameTournamentType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.title (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:51Z | runtime_introspection | Read-only REPL inventory: 78 symbols and 77 relationships.
