# gui.impl.lobby.live_ops_web_events.entry_point_view runtime API

- Module: gui.impl.lobby.live_ops_web_events.entry_point_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:14Z
- Symbols: 77
- Resources: 0

## Runtime symbols

### gui.impl.lobby.live_ops_web_events.entry_point_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "EVENT_STATE_TO_UI_STATE_MAPPING", 
    "EntryPointTooltipView", 
    "EntryPointViewModel", 
    "Event", 
    "EventState", 
    "ILiveOpsWebEventsController", 
    "LiveOpsWebEventsEntryPointComponent", 
    "LiveOpsWebEventsEntryPointInjectMeta", 
    "LiveOpsWebEventsEntryPointView", 
    "R", 
    "State", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency", 
    "nextTick"
  ]
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_EntryPointTooltipView__liveOpsWebEventsController", 
    "_EntryPointTooltipView__state", 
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

### gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointTooltipView"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointTooltipView"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getIsFirstEntry", 
    "getIsHighQualityPreset", 
    "getIsSmall", 
    "getIsVisited", 
    "onClick", 
    "setIsFirstEntry", 
    "setIsHighQualityPreset", 
    "setIsSmall", 
    "setIsVisited"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.live_ops_web_events.entry_point_base.EntryPointBase"
  ]
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel.getIsFirstEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel.getIsHighQualityPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel.getIsSmall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel.getIsVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel.setIsFirstEntry

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel.setIsHighQualityPreset

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel.setIsSmall

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel.setIsVisited

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.EventState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "EVENT_ACTIVE", 
    "POST_EVENT", 
    "PRE_EVENT", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "canShowEventsTab", 
    "canShowHangarEntryPoint", 
    "eventConfig", 
    "eventEnd", 
    "eventStart", 
    "eventState", 
    "eventUniqueName", 
    "eventUrl", 
    "getEventTabVisited", 
    "getIsFirstEventEntry", 
    "isEnabled", 
    "isEntryPointSmall", 
    "isHighQualityPreset", 
    "markEventEntered", 
    "markEventTabVisited", 
    "onEventStateChanged", 
    "onSettingsChanged", 
    "postEventEnd", 
    "preEventStart", 
    "previousEventState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.canShowEventsTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.canShowHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.eventConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.eventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.eventStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.eventState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.eventUniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.eventUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.getEventTabVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.getIsFirstEventEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.isEntryPointSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.isHighQualityPreset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.markEventEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.markEventTabVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.postEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.preEventStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.previousEventState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_LiveOpsWebEventsEntryPointComponent__createInject", 
    "_LiveOpsWebEventsEntryPointComponent__onViewSizeChanged", 
    "_addInjectContentListeners", 
    "_makeInjectView", 
    "_onPopulate", 
    "_removeInjectContentListeners"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.LiveOpsWebEventsEntryPointInjectMeta.LiveOpsWebEventsEntryPointInjectMeta"
  ]
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent._LiveOpsWebEventsEntryPointComponent__createInject

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent._LiveOpsWebEventsEntryPointComponent__onViewSizeChanged

- Kind: method
- Signature: (self, isSmall)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent._addInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent._makeInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent._onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent._removeInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointInjectMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setIsSmallS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointInjectMeta.as_setIsSmallS

- Kind: method
- Signature: (self, isSmall)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointInjectMeta"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_LiveOpsWebEventsEntryPointView__liveOpsWebEventsController", 
    "_LiveOpsWebEventsEntryPointView__onClick", 
    "_LiveOpsWebEventsEntryPointView__onSettingsChanged", 
    "_LiveOpsWebEventsEntryPointView__updateViewModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView._LiveOpsWebEventsEntryPointView__onClick

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView._LiveOpsWebEventsEntryPointView__onSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView._LiveOpsWebEventsEntryPointView__updateViewModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.State

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "EVENT_ACTIVE", 
    "POST_EVENT", 
    "PRE_EVENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ViewFlags"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl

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

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings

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

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings"
}

### gui.impl.lobby.live_ops_web_events.entry_point_view.nextTick

- Kind: function
- Signature: (func)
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

- gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointTooltipView — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointTooltipView — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel.getIsFirstEntry (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel.getIsHighQualityPreset (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel.getIsSmall (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel.getIsVisited (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel.setIsFirstEntry (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel.setIsHighQualityPreset (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel.setIsSmall (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel.setIsVisited (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.EntryPointViewModel — INHERITS → gui.impl.gen.view_models.views.lobby.live_ops_web_events.entry_point_base.EntryPointBase (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_view.EventState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.canShowEventsTab (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.canShowHangarEntryPoint (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.getEventTabVisited (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.getIsFirstEventEntry (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.markEventEntered (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.markEventTabVisited (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.eventConfig (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.eventEnd (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.eventStart (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.eventState (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.eventUniqueName (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.eventUrl (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.isEntryPointSmall (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.isHighQualityPreset (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.postEventEnd (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.preEventStart (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController.previousEventState (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ILiveOpsWebEventsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent._LiveOpsWebEventsEntryPointComponent__createInject (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent._LiveOpsWebEventsEntryPointComponent__onViewSizeChanged (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent._addInjectContentListeners (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent._makeInjectView (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent._onPopulate (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent._removeInjectContentListeners (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointComponent — INHERITS → gui.Scaleform.daapi.view.meta.LiveOpsWebEventsEntryPointInjectMeta.LiveOpsWebEventsEntryPointInjectMeta (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointInjectMeta — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointInjectMeta.as_setIsSmallS (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointInjectMeta — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView._LiveOpsWebEventsEntryPointView__onClick (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView._LiveOpsWebEventsEntryPointView__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView._LiveOpsWebEventsEntryPointView__updateViewModel (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView._getEvents (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView._onLoading (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView.viewModel (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_view.LiveOpsWebEventsEntryPointView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_view.State — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_view — IMPORTS → Event (Runtime module namespace reference)
- gui.impl.lobby.live_ops_web_events.entry_point_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:59:21Z | runtime_introspection | Read-only REPL inventory: 77 symbols and 79 relationships.
