# gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner runtime API

- Module: gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:05Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "EventBannerState", 
    "OperationIDs", 
    "PM4BannerTooltipView", 
    "PM4EventBunner", 
    "PM_BRANCH", 
    "PersonalMission4", 
    "R", 
    "StandardEventBanner", 
    "absolute_import", 
    "backport", 
    "isIntroShown", 
    "isPM4BannerAnimationShown", 
    "markPM4BannerAnimationShown", 
    "showPersonalMissionMainWindow"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.EventBannerState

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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.EventBannerState", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.OperationIDs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "OPERATION_FIRST", 
    "OPERATION_FOURTH", 
    "OPERATION_SECOND", 
    "OPERATION_THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4BannerTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "NAME", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "introDescription", 
    "onAppearAnimationPlayed", 
    "onClick", 
    "playAppearAnim"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/pm4_event_banner.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner.onAppearAnimationPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/pm4_event_banner.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/pm4_event_banner.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM_BRANCH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PersonalMission4

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CHECKED_PM4_POINTS", 
    "INTRO_OP_11", 
    "OPERATION_SHOWN", 
    "PART_NO", 
    "PM_BANNER_ANIMATION_KEY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner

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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.hasRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.iconsPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.timerText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.videosPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.isIntroShown

- Kind: function
- Signature: (intro, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "intro", 
      "branchID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_missions_30/views_helpers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.isPM4BannerAnimationShown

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
    "filename": "scripts/client/gui/impl/lobby/personal_missions_30/views_helpers.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.markPM4BannerAnimationShown

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.showPersonalMissionMainWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "operationID", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 3069, 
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

- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.EventBannerState — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.EventBannerState._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.OperationIDs — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.OperationIDs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4BannerTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner.onAppearAnimationPlayed (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner.onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner.introDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM4EventBunner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.PersonalMission4 — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.title (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner.StandardEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.pm4_event_banner — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:05Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 32 relationships.
