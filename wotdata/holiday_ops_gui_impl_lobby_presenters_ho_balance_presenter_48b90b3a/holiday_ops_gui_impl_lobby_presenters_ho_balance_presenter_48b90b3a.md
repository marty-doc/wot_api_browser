# holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter runtime API

- Module: holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:55:28Z
- Symbols: 282
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "CollectState", 
    "CollectorTooltipType", 
    "EVENT_BUS_SCOPE", 
    "GladeResourcesState", 
    "GladeState", 
    "HOBalancePresenter", 
    "HOCurrency", 
    "HOObjects", 
    "HOResourcesConvertPopover", 
    "HOWidgetTopMenu", 
    "HoResourceModel", 
    "HoResourcesBalanceModel", 
    "HolidayOpsNavigation", 
    "HolidayOpsObserver", 
    "IFriendServiceController", 
    "IHolidayOpsController", 
    "IHolidayOpsTriggerHintsController", 
    "ISettingsCore", 
    "IWalletController", 
    "LobbyStateMachine", 
    "NyResourceCollectorTooltip", 
    "R", 
    "RESOURCES_ORDER", 
    "ResourceTooltip", 
    "ResourcesEvent", 
    "SimpleNotifier", 
    "TriggerHintsStates", 
    "ViewComponent", 
    "ViewWithSidebarStateObserver", 
    "absolute_import", 
    "dependency", 
    "findFirst", 
    "g_playerEvents", 
    "getCollectingCooldownTime", 
    "getHOGeneralConfig", 
    "getLobbyStateMachine", 
    "isCollectingAvailable", 
    "isExtraCollectingAvailable", 
    "replaceNoneKwargsModel", 
    "time_utils", 
    "typing"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.CollectState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AVAILABLE", 
    "AVAILABLEEXTRA", 
    "COLLECTED", 
    "FINISHED", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.CollectorTooltipType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AVAILABLE", 
    "AVAILABLEEXTRA", 
    "COLLECTED", 
    "FINISHED", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeResourcesState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.GladeTabState"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getObject", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState.getObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "_HOBalancePresenter__friendsService", 
    "_HOBalancePresenter__getCollectState", 
    "_HOBalancePresenter__isResourcesTabOpened", 
    "_HOBalancePresenter__onBalanceUpdated", 
    "_HOBalancePresenter__onCollectResources", 
    "_HOBalancePresenter__onCollectingUpdateLock", 
    "_HOBalancePresenter__onCollectingUpdateResource", 
    "_HOBalancePresenter__onDataUpdated", 
    "_HOBalancePresenter__onGoToResources", 
    "_HOBalancePresenter__onResourceCollected", 
    "_HOBalancePresenter__onServerSettingsChanged", 
    "_HOBalancePresenter__onSidebarSelected", 
    "_HOBalancePresenter__onTriggerHintsStateChanged", 
    "_HOBalancePresenter__onWalletChanged", 
    "_HOBalancePresenter__settingsCore", 
    "_HOBalancePresenter__stopNotification", 
    "_HOBalancePresenter__switchSubView", 
    "_HOBalancePresenter__triggerHintsController", 
    "_HOBalancePresenter__updateCollecting", 
    "_HOBalancePresenter__updatePanel", 
    "_HOBalancePresenter__updateResource", 
    "_HOBalancePresenter__updateResources", 
    "_HOBalancePresenter__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_friendsService", 
    "_getEvents", 
    "_getListeners", 
    "_hoController", 
    "_initialize", 
    "_onLoading", 
    "createPopOverContent", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__getCollectState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__isResourcesTabOpened

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onBalanceUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onCollectResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onCollectingUpdateLock

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onCollectingUpdateResource

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onDataUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onGoToResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onResourceCollected

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onServerSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onSidebarSelected

- Kind: method
- Signature: (self, tabName, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tabName", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onTriggerHintsStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onWalletChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__switchSubView

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__updateCollecting

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__updatePanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__updateResource

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__updateResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOCurrency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "AMBER", 
    "CRYSTAL", 
    "EMERALD", 
    "IRON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_GROUP", 
    "CHALLENGE", 
    "FIELD_KITCHEN", 
    "GIFT_MACHINE", 
    "GIFT_MACHINE_SIDE", 
    "MARKETPLACE", 
    "RESOURCES", 
    "SACK_OWNER", 
    "SCULPTURE", 
    "TOWN", 
    "TREE", 
    "UPGRADABLE_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_HOResourcesConvertPopover__checkConvertResult", 
    "_HOResourcesConvertPopover__hoController", 
    "_HOResourcesConvertPopover__lootBoxes", 
    "_HOResourcesConvertPopover__onChangeResourcesType", 
    "_HOResourcesConvertPopover__onConvertClick", 
    "_HOResourcesConvertPopover__updateAvailableResources", 
    "_HOResourcesConvertPopover__updateBoxesAvailability", 
    "_HOResourcesConvertPopover__updateWallet", 
    "_HOResourcesConvertPopover__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_convert", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "_onGoToQuests", 
    "_onGoToRewardKits", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__checkConvertResult

- Kind: method
- Signature: (result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/ho_resources_convert_popover.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__onChangeResourcesType

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/ho_resources_convert_popover.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__onConvertClick

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/ho_resources_convert_popover.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__updateAvailableResources

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__updateBoxesAvailability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/ho_resources_convert_popover.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__updateWallet

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/ho_resources_convert_popover.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._convert

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/ho_resources_convert_popover.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/ho_resources_convert_popover.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/ho_resources_convert_popover.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._onGoToQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/ho_resources_convert_popover.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._onGoToRewardKits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/ho_resources_convert_popover.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/ho_resources_convert_popover.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/ho_resources_convert_popover.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOWidgetTopMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL_FRIEND_HANGAR", 
    "ALL_PLAYER_HANGAR", 
    "CHALLENGE", 
    "FRIENDS", 
    "FRIEND_CHALLENGE", 
    "FRIEND_GLADE", 
    "GIFT_MACHINE", 
    "GLADE", 
    "MARKETPLACE", 
    "REWARDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getType", 
    "getValue", 
    "setType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resource_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resource_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resource_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resource_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resource_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getCollectCooldown", 
    "getCollectState", 
    "getIsFriendHangar", 
    "getIsHintVisible", 
    "getIsResourcesTabOpen", 
    "getIsWalletAvailable", 
    "getResources", 
    "getResourcesType", 
    "onCollectResources", 
    "onGoToResources", 
    "pollCollectCooldown", 
    "setCollectCooldown", 
    "setCollectState", 
    "setIsFriendHangar", 
    "setIsHintVisible", 
    "setIsResourcesTabOpen", 
    "setIsWalletAvailable", 
    "setResources"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resources_balance_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getCollectCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resources_balance_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getCollectState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resources_balance_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getIsFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resources_balance_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getIsHintVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resources_balance_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getIsResourcesTabOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resources_balance_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getIsWalletAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resources_balance_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resources_balance_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getResourcesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resources_balance_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setCollectCooldown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resources_balance_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setCollectState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resources_balance_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setIsFriendHangar

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resources_balance_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setIsHintVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resources_balance_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setIsResourcesTabOpen

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resources_balance_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setIsWalletAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resources_balance_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setResources

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resources_balance_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_navigationState", 
    "clear", 
    "closeMainViewInProcess", 
    "getCurrentMenuName", 
    "getCurrentObject", 
    "getNavigationState", 
    "onVSEObjectChanged", 
    "setCurrentMenuName", 
    "setObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.clear

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.closeMainViewInProcess

- Kind: method
- Signature: (cls, isClose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "isClose"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.getCurrentMenuName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.getCurrentObject

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.getNavigationState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.setCurrentMenuName

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.setObject

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/observers.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/observers.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/observers.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/observers.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.addBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.collectFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.deleteBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "choiceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "initialResourceID", 
      "receivedResourceID", 
      "initialValue", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "toyID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTriggered"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisited"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "menuName", 
      "tabName", 
      "isReset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "checkForGuestARequirements", 
    "checkForMarketplaceRequirements", 
    "checkForTournamentRequirements", 
    "getActiveMenuTabs", 
    "hide", 
    "onStateChanged", 
    "setActiveSidebarTabs", 
    "triggerHintsState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.checkForGuestARequirements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withoutResourceCheck"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.checkForMarketplaceRequirements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withoutHintSkippedCheck"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.checkForTournamentRequirements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withoutHintSkippedCheck"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.getActiveMenuTabs

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.setActiveSidebarTabs

- Kind: method
- Signature: (self, model, menuName, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "menuName", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.triggerHintsState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_LobbyStateMachine__findPreviousVisibleState", 
    "_LobbyStateMachine__findRelevantTransition", 
    "_LobbyStateMachine__getBackNavigationTargetAndParams", 
    "_LobbyStateMachine__sortNavigationQueue", 
    "_LobbyStateMachine__updateVisibleRoute", 
    "_Node__counter", 
    "_getListeners", 
    "_process", 
    "addHistoryRemovableStateSelector", 
    "addNavigationTransitionFromParent", 
    "addState", 
    "addStateConfigurator", 
    "addTransitionConfigurator", 
    "backNavigationDescription", 
    "configure", 
    "findOwningSubtree", 
    "getEmptyStateInSubtreeOf", 
    "getNonEmptyEnteredStates", 
    "getRelatedView", 
    "getStateByCls", 
    "getStateByID", 
    "getStateByViewKey", 
    "getStateFromView", 
    "getUntrackedStateFor", 
    "post", 
    "removeSubtreePrefix", 
    "start", 
    "stop", 
    "visibleRouteInfo", 
    "visibleState"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine", 
    "helpers.events_handler.EventsHandler"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._LobbyStateMachine__findPreviousVisibleState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._LobbyStateMachine__findRelevantTransition

- Kind: method
- Signature: (self, transitions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "transitions"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._LobbyStateMachine__getBackNavigationTargetAndParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentVisibleState", 
      "peekOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._LobbyStateMachine__sortNavigationQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._LobbyStateMachine__updateVisibleRoute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._process

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transitions", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.addHistoryRemovableStateSelector

- Kind: method
- Signature: (self, selector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selector"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.addNavigationTransitionFromParent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "transitionType", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "TransitionType.INTERNAL", 
      "False"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.addState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.addStateConfigurator

- Kind: method
- Signature: (self, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.addTransitionConfigurator

- Kind: method
- Signature: (self, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.backNavigationDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.configure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.findOwningSubtree

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getEmptyStateInSubtreeOf

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getNonEmptyEnteredStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "predicate", 
      "onlyLeaves", 
      "withNavigationDescription"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      "False"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getRelatedView

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getStateByCls

- Kind: method
- Signature: (self, cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getStateByID

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getStateByViewKey

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81951, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getStateFromView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getUntrackedStateFor

- Kind: method
- Signature: (self, scope, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "scope", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.post

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.removeSubtreePrefix

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "doValidate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.visibleRouteInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.visibleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.NyResourceCollectorTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_NyResourceCollectorTooltip__itemsCache", 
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

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.NyResourceCollectorTooltip._onLoading

- Kind: method
- Signature: (self, collectorTooltipType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.NyResourceCollectorTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectorTooltipType"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_resource_collector_tooltip.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.NyResourceCollectorTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.NyResourceCollectorTooltip"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourceTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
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

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourceTooltip._onLoading

- Kind: method
- Signature: (self, resourceType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourceTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceType"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/resource_tooltip.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourceTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourceTooltip"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourcesEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FRIEND_RESOURCE_COLLECTED", 
    "RESOURCE_COLLECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.SimpleNotifier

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

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.SimpleNotifier", 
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

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.TriggerHintsStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DECORATION_ZONES", 
    "GUESTA", 
    "MARKETPLACE", 
    "NONE", 
    "RESOURCES", 
    "TOURNAMENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver.onEnterState

- Kind: method
- Signature: (self, state, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver.onExitState

- Kind: method
- Signature: (self, state, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.getCollectingCooldownTime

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

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.getHOGeneralConfig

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

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.getLobbyStateMachine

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
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.isCollectingAvailable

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

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.isExtraCollectingAvailable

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

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 6, 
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

- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.CollectState — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.CollectorTooltipType — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeResourcesState — INHERITS → holiday_ops.gui.impl.lobby.states.GladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__getCollectState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onBalanceUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onCollectResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onCollectingUpdateLock (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onCollectingUpdateResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onGoToResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onResourceCollected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onSidebarSelected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onTriggerHintsStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onWalletChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__stopNotification (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__switchSubView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__updateCollecting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__updatePanel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__updateResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__updateResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._getListeners (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter.createPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__isResourcesTabOpened (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOCurrency — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOObjects — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__checkConvertResult (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__onChangeResourcesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__onConvertClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__updateAvailableResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__updateBoxesAvailability (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__updateWallet (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._convert (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._onGoToQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._onGoToRewardKits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover — INHERITS → gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOWidgetTopMenu — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel.getType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel.getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel.setType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel.setValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getCollectCooldown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getCollectState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getIsFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getIsHintVisible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getIsResourcesTabOpen (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getIsWalletAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getResourcesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setCollectCooldown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setCollectState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setIsFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setIsHintVisible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setIsResourcesTabOpen (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setIsWalletAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.closeMainViewInProcess (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.getCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.getCurrentObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.getNavigationState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.setCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.setObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver.onExitState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.checkForGuestARequirements (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.checkForMarketplaceRequirements (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.checkForTournamentRequirements (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.getActiveMenuTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.hide (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.setActiveSidebarTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.triggerHintsState (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.applySetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.applySettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.applyStorages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.clearStorages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.confirmChanges (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.getApplyMethod (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.getSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.isSettingChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.packSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.previewSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.revertSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.interfaceScale (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.isReady (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.options (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.storages (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController.componentsStatuses (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController.isAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController.isNotAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController.isSyncing (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController.status (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._LobbyStateMachine__findPreviousVisibleState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._LobbyStateMachine__findRelevantTransition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._LobbyStateMachine__getBackNavigationTargetAndParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._LobbyStateMachine__sortNavigationQueue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._LobbyStateMachine__updateVisibleRoute (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._getListeners (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._process (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.addHistoryRemovableStateSelector (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.addNavigationTransitionFromParent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.addState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.addStateConfigurator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.addTransitionConfigurator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.configure (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.findOwningSubtree (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getEmptyStateInSubtreeOf (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getNonEmptyEnteredStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getRelatedView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getStateByCls (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getStateByID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getStateByViewKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getStateFromView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getUntrackedStateFor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.post (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.removeSubtreePrefix (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.start (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.stop (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.backNavigationDescription (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.visibleRouteInfo (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.visibleState (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — INHERITS → frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.NyResourceCollectorTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.NyResourceCollectorTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.NyResourceCollectorTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.NyResourceCollectorTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.NyResourceCollectorTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourceTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourceTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourceTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourceTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourceTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourcesEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.SimpleNotifier — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.TriggerHintsStates — INHERITS → enum.IntEnum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._constructChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._getChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._getRoot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._initChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._registerChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._setChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.dependencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.dependents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver.onExitState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:55:28Z | runtime_introspection | Read-only REPL inventory: 282 symbols and 278 relationships.
