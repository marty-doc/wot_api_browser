# last_stand.gui.impl.lobby.ls_entry_point runtime API

- Module: last_stand.gui.impl.lobby.ls_entry_point
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:00:33Z
- Symbols: 124
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.ls_entry_point

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AccountSettingsKeys", 
    "EventBannerState", 
    "EventBannerTooltipView", 
    "EventBannersContainer", 
    "IEventsService", 
    "ILSArtefactsController", 
    "ILSController", 
    "ILSDifficultyMissionsController", 
    "LAST_STAND_HANGAR_ALIASES", 
    "LSEventBanner", 
    "R", 
    "StandardEventBanner", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getSettings", 
    "isLSEntryPointAvailable", 
    "setSettings", 
    "time_utils", 
    "typing"
  ]
}

### last_stand.gui.impl.lobby.ls_entry_point.AccountSettingsKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AMMO_PANEL_PRESET", 
    "AWARD_UNLOCK_LEVELS", 
    "CAROUSEL_FILTER_DEF", 
    "CHAT_FIRST_SEEN", 
    "EVENT_KEY", 
    "FAVORITES_VEHICLE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_EVENT_NEW", 
    "IS_VOIP_IN_BATTLE_ACTIVATED", 
    "META_INTRO_VIEW_SHOWED", 
    "PERSISTENT_EVENT_KEY", 
    "PROMO_SCREEN_SHOWED", 
    "SELECTED_LEVEL", 
    "SOUND", 
    "STORY_POINT_VOICEOVER_MUTED", 
    "UNLOCK_LEVELS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.ls_entry_point.EventBannerState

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

### last_stand.gui.impl.lobby.ls_entry_point.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.EventBannerState", 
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

### last_stand.gui.impl.lobby.ls_entry_point.EventBannerTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventBannerTooltipView__performanceRisk", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "lsCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.lobby.ls_entry_point.EventBannerTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.EventBannerTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/tooltips/event_banner_tooltip.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.EventBannerTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.EventBannerTooltipView"
}

### last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer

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

### last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer"
}

### last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer", 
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

### last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer", 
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

### last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer", 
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

### last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer", 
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

### last_stand.gui.impl.lobby.ls_entry_point.IEventsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "finalize", 
    "getEntries", 
    "getEntryData", 
    "isAvailable", 
    "onEventsListChanged", 
    "startListening", 
    "stopListening", 
    "updateEntries"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### last_stand.gui.impl.lobby.ls_entry_point.IEventsService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.IEventsService.getEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.IEventsService.getEntryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.IEventsService.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.IEventsService"
}

### last_stand.gui.impl.lobby.ls_entry_point.IEventsService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.IEventsService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.IEventsService.updateEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "artefactsSorted", 
    "geArtefactIDFromOpenToken", 
    "getArtefact", 
    "getArtefactIDByIndex", 
    "getArtefactProgressPointsCost", 
    "getArtefactsCount", 
    "getAvailableArtefactProgress", 
    "getCurrentArtefactProgress", 
    "getFinalArtefact", 
    "getIndex", 
    "getKingRewardArtefact", 
    "getLackOfPointsForArtefact", 
    "getLackOfPointsForArtefacts", 
    "getLastUnopenedArtefactId", 
    "getMainGift", 
    "getMaxArtefactsProgress", 
    "getProgressPointsQuantity", 
    "getRareAttachmentsFromArtefact", 
    "isAnyArtefactsHasLootBoxGift", 
    "isArtefactHasLootBoxGift", 
    "isArtefactOpened", 
    "isArtefactReceived", 
    "isEnabled", 
    "isFinalArtefact", 
    "isKingRewardArtefact", 
    "isProgressCompleted", 
    "onArtefactSettingsUpdated", 
    "onArtefactStatusUpdated", 
    "onProgressPointsUpdated", 
    "openArtefact", 
    "regularArtefacts", 
    "remainNotOpened", 
    "resetSelectedArtefactID", 
    "selectedArtefactID"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.artefactsSorted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.geArtefactIDFromOpenToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getArtefact

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getArtefactIDByIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getArtefactProgressPointsCost

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getArtefactsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getAvailableArtefactProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getCurrentArtefactProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getFinalArtefact

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getIndex

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getKingRewardArtefact

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getLackOfPointsForArtefact

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getLackOfPointsForArtefacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getLastUnopenedArtefactId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getMainGift

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getMaxArtefactsProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getProgressPointsQuantity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getRareAttachmentsFromArtefact

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isAnyArtefactsHasLootBoxGift

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isArtefactHasLootBoxGift

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isArtefactOpened

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isArtefactReceived

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isFinalArtefact

- Kind: method
- Signature: (self, artefect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isKingRewardArtefact

- Kind: method
- Signature: (self, artefect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isProgressCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.openArtefact

- Kind: method
- Signature: (self, artefactID, isSkipQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "artefactID", 
      "isSkipQuest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.regularArtefacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.remainNotOpened

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.resetSelectedArtefactID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.selectedArtefactID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController"
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "addArenaIDToCache", 
    "getAggregatedMissionRewards", 
    "getCompletedMissionsIndexByDifficulty", 
    "getIndexes", 
    "getMission", 
    "getMissionByIndex", 
    "getMissionIDByIndex", 
    "getMissionsCount", 
    "isArenaIDInCache", 
    "isEnabled", 
    "isProgressCompleted", 
    "missionsSorted", 
    "onDifficultyMissionsStatusUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.addArenaIDToCache

- Kind: method
- Signature: (self, arenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getAggregatedMissionRewards

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "difficulty"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getCompletedMissionsIndexByDifficulty

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "difficulty"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getIndexes

- Kind: method
- Signature: (self, missionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getMission

- Kind: method
- Signature: (self, missionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getMissionByIndex

- Kind: method
- Signature: (self, difficulty, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "difficulty", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getMissionIDByIndex

- Kind: method
- Signature: (self, difficulty, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "difficulty", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getMissionsCount

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "difficulty"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.isArenaIDInCache

- Kind: method
- Signature: (self, arenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.isProgressCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.missionsSorted

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "difficulty"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.LAST_STAND_HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "LS_BROWSER", 
    "LS_ENTRY_POINT", 
    "LS_HANGAR", 
    "LS_HERO_PREVIEW", 
    "LS_MODULE_INFO", 
    "LS_REWARD_PATH", 
    "LS_VEHICLE_PREVIEW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "NAME", 
    "_LSEventBanner__eventsService", 
    "_LSEventBanner__getState", 
    "_LSEventBanner__onUpdate", 
    "_lsArtefactsCtrl", 
    "_lsCtrl", 
    "_lsDifficultyMissionsCtrl", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "showTimerBeforeEventEnd", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner._LSEventBanner__getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_entry_point.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner._LSEventBanner__onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_entry_point.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_entry_point.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_entry_point.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_entry_point.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_entry_point.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_entry_point.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.showTimerBeforeEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner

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

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner", 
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

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.hasRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.iconsPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.timerText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.videosPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

### last_stand.gui.impl.lobby.ls_entry_point.getSettings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "ls26.2_keys_EU"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/ls_account_settings.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_entry_point.isLSEntryPointAvailable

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

### last_stand.gui.impl.lobby.ls_entry_point.setSettings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "value", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "ls26.2_keys_EU"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/ls_account_settings.py", 
    "first_line": 67, 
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

- last_stand.gui.impl.lobby.ls_entry_point.AccountSettingsKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_entry_point.EventBannerState — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.EventBannerState._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_entry_point.EventBannerTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.EventBannerTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.EventBannerTooltipView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.EventBannerTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.EventBannerTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer.getEventBanner (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer.events (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_entry_point.IEventsService — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.IEventsService.finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.IEventsService — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.IEventsService.getEntries (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.IEventsService — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.IEventsService.getEntryData (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.IEventsService — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.IEventsService.startListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.IEventsService — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.IEventsService.stopListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.IEventsService — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.IEventsService.updateEntries (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.IEventsService — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.IEventsService.isAvailable (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.IEventsService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.artefactsSorted (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.geArtefactIDFromOpenToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getArtefactIDByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getArtefactProgressPointsCost (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getArtefactsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getAvailableArtefactProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getCurrentArtefactProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getFinalArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getLackOfPointsForArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getLackOfPointsForArtefacts (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getLastUnopenedArtefactId (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getMainGift (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getMaxArtefactsProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getProgressPointsQuantity (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getRareAttachmentsFromArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isAnyArtefactsHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isArtefactHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isArtefactOpened (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isArtefactReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isFinalArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.openArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.regularArtefacts (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.remainNotOpened (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.resetSelectedArtefactID (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.selectedArtefactID (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.addArenaIDToCache (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getAggregatedMissionRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getCompletedMissionsIndexByDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getIndexes (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getMission (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getMissionByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getMissionIDByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getMissionsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.isArenaIDInCache (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.missionsSorted (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_entry_point.LAST_STAND_HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner._LSEventBanner__getState (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner._LSEventBanner__onUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.onAppear (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.onClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.onDisappear (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.bannerState (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.borderColor (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.inProgressDescription (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.introDescription (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.isMode (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.playAppearAnim (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.timerValue (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.fillModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.bannerState (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.borderColor (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.eventEndDate (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.eventStartDate (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.hasRewards (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.iconsPath (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.introDescription (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.isMode (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.timerText (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.timerValue (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.title (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.videosPath (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_entry_point — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.impl.lobby.ls_entry_point — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.ls_entry_point — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- last_stand.gui.impl.lobby.ls_entry_point — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:00:33Z | runtime_introspection | Read-only REPL inventory: 124 symbols and 124 relationships.
