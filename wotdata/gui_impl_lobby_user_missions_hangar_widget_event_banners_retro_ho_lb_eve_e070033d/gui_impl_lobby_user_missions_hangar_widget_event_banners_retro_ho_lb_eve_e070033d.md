# gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner runtime API

- Module: gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:06Z
- Symbols: 101
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "EventBannerState", 
    "EventBannersContainer", 
    "IEventsService", 
    "ILootBoxSystemController", 
    "Notifiable", 
    "ONE_HOUR", 
    "R", 
    "RETRO_HO_LB_APPEAR_ANIMATION_SHOWN", 
    "RETRO_HO_LB_ENTRY_POINT", 
    "RETRO_HO_LB_EVENT_NAME", 
    "RETRO_HO_LB_INTRO_SEEN", 
    "RetroHoLbEventBanner", 
    "SimpleNotifier", 
    "StandardEventBanner", 
    "ViewID", 
    "Views", 
    "_ACTIVE_STATES", 
    "_INTRO_BORDER_COLOR", 
    "_SHOW_TIMER_BEFORE_END", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getServerUTCTime", 
    "isRetroHoLbBannerAvailable", 
    "logging", 
    "typing"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannerState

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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannerState", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannersContainer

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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannersContainer"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannersContainer", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannersContainer", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannersContainer", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannersContainer", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService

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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService.getEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService.getEntryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService.updateEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.eventNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getActiveBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "setting"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "box"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.isLootBoxesAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.mainEntryPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.resetStatistics

- Kind: method
- Signature: (self, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventName", 
      "setting", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Notifiable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ONE_HOUR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RETRO_HO_LB_APPEAR_ANIMATION_SHOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RETRO_HO_LB_ENTRY_POINT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RETRO_HO_LB_EVENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RETRO_HO_LB_INTRO_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "NAME", 
    "_RetroHoLbEventBanner__eventsService", 
    "_RetroHoLbEventBanner__getBannerState", 
    "_RetroHoLbEventBanner__getTimeToUpdate", 
    "_RetroHoLbEventBanner__isEndingSoon", 
    "_RetroHoLbEventBanner__lootBoxes", 
    "_RetroHoLbEventBanner__onUpdate", 
    "bannerState", 
    "borderColor", 
    "eventEndDate", 
    "eventStartDate", 
    "hasTooltip", 
    "inProgressDescription", 
    "introDescription", 
    "onAppearAnimationPlayed", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "showTimerBeforeEventEnd", 
    "startPersistentListening", 
    "stopPersistentListening", 
    "timerValue", 
    "title"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner._RetroHoLbEventBanner__getBannerState

- Kind: method
- Signature: (endDate, currentTime, isIntroSeen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "endDate", 
      "currentTime", 
      "isIntroSeen"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/retro_ho_lb_event_banner.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner._RetroHoLbEventBanner__getTimeToUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/retro_ho_lb_event_banner.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner._RetroHoLbEventBanner__isEndingSoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/retro_ho_lb_event_banner.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner._RetroHoLbEventBanner__onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/retro_ho_lb_event_banner.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.hasTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.onAppearAnimationPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/retro_ho_lb_event_banner.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/retro_ho_lb_event_banner.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/retro_ho_lb_event_banner.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/retro_ho_lb_event_banner.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.showTimerBeforeEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/retro_ho_lb_event_banner.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.stopPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/retro_ho_lb_event_banner.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.SimpleNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner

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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.hasRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.iconsPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.timerText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.videosPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ViewID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AUTOOPEN", 
    "INFO", 
    "INTRO", 
    "MAIN", 
    "SHOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Views

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_ViewsResolver__loaders", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.lootbox_system.base.common._ViewsResolver"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner._INTRO_BORDER_COLOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner._SHOW_TIMER_BEFORE_END

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.getServerUTCTime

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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.isRetroHoLbBannerAvailable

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannerState — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannerState._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannersContainer — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannersContainer.events (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService.getEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService.getEntryData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService.updateEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService.isAvailable (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.IEventsService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ILootBoxSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Notifiable — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Notifiable.addNotificator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Notifiable — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Notifiable.addNotificators (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Notifiable — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Notifiable.clearNotification (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Notifiable — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Notifiable.startNotification (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Notifiable — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Notifiable.stopNotification (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner._RetroHoLbEventBanner__getBannerState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner._RetroHoLbEventBanner__getTimeToUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner._RetroHoLbEventBanner__isEndingSoon (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner._RetroHoLbEventBanner__onUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.onAppearAnimationPlayed (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.onDisappear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.startPersistentListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.stopPersistentListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.eventEndDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.eventStartDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.hasTooltip (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.inProgressDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.introDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.timerValue (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner.title (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.RetroHoLbEventBanner — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.SimpleNotifier — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.title (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.StandardEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ViewID — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner.ViewID — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner — EXPOSES_RUNTIME_INSTANCE → gui.lootbox_system.base.common._ViewsResolver (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.retro_ho_lb_event_banner — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:06Z | runtime_introspection | Read-only REPL inventory: 101 symbols and 97 relationships.
