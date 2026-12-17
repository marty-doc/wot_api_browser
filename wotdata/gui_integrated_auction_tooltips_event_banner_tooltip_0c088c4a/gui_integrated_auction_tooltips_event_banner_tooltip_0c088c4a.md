# gui.integrated_auction.tooltips.event_banner_tooltip runtime API

- Module: gui.integrated_auction.tooltips.event_banner_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:23Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### gui.integrated_auction.tooltips.event_banner_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AUCTION_ENTRY_POINT_NAME", 
    "AuctionEventBannerTooltipModel", 
    "EventBannerTooltip", 
    "IEventsService", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency", 
    "getServerUTCTime", 
    "getTimestampByStrDate"
  ]
}

### gui.integrated_auction.tooltips.event_banner_tooltip.AUCTION_ENTRY_POINT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getIsAvailable", 
    "getTimerValue", 
    "setIsAvailable", 
    "setTimerValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/integrated_auction/tooltips/auction_event_banner_tooltip_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel.getIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/integrated_auction/tooltips/auction_event_banner_tooltip_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel.getTimerValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/integrated_auction/tooltips/auction_event_banner_tooltip_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel.setIsAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/integrated_auction/tooltips/auction_event_banner_tooltip_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel.setTimerValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/integrated_auction/tooltips/auction_event_banner_tooltip_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_EventBannerTooltip__eventService", 
    "_EventBannerTooltip__getAuctionStart", 
    "_EventBannerTooltip__getIsAvailable", 
    "_EventBannerTooltip__getTimerValue", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip._EventBannerTooltip__getAuctionStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/integrated_auction/tooltips/event_banner_tooltip.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip._EventBannerTooltip__getIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/integrated_auction/tooltips/event_banner_tooltip.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip._EventBannerTooltip__getTimerValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/integrated_auction/tooltips/event_banner_tooltip.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/integrated_auction/tooltips/event_banner_tooltip.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip"
}

### gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService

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

### gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService", 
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

### gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.getEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService", 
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

### gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.getEntryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService", 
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

### gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService"
}

### gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService", 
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

### gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService", 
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

### gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.updateEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService", 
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

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl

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

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl", 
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

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl", 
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

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl", 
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

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl", 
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

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl", 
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

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl", 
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

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl", 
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

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl", 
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

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl", 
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

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl", 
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

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl", 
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

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl", 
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

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl", 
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

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl", 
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

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings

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

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings", 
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

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings"
}

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings"
}

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings"
}

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings"
}

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings"
}

### gui.integrated_auction.tooltips.event_banner_tooltip.getServerUTCTime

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

### gui.integrated_auction.tooltips.event_banner_tooltip.getTimestampByStrDate

- Kind: function
- Signature: (dateStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dateStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 118, 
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

- gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel._initialize (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel.getIsAvailable (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel.getTimerValue (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel.setIsAvailable (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel.setTimerValue (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip._EventBannerTooltip__getAuctionStart (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip._EventBannerTooltip__getIsAvailable (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip._EventBannerTooltip__getTimerValue (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip._onLoading (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip — DECLARES_PROPERTY → gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip.viewModel (Runtime property descriptor)
- gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.finalize (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.getEntries (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.getEntryData (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.startListening (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.stopListening (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.updateEntries (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService — DECLARES_PROPERTY → gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.isAvailable (Runtime property descriptor)
- gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings — DECLARES_METHOD → gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.integrated_auction.tooltips.event_banner_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:23Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 45 relationships.
