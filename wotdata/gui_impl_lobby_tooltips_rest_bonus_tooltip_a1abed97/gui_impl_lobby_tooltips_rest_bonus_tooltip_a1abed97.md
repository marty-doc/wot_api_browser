# gui.impl.lobby.tooltips.rest_bonus_tooltip runtime API

- Module: gui.impl.lobby.tooltips.rest_bonus_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:00Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tooltips.rest_bonus_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IItemsCache", 
    "IRestBonusController", 
    "R", 
    "RestBonusTooltip", 
    "RestBonusTooltipModel", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency", 
    "time_utils"
  ]
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache"
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache"
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache"
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "dailyXPFactor", 
    "getActualXPFactor", 
    "getDailyResetTime", 
    "getRestBonusExpiryTime", 
    "getXpFactor", 
    "hasActiveBattleQuest", 
    "isRestBonusQuestID", 
    "onUpdated", 
    "restBonusQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController"
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.getActualXPFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.getDailyResetTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.getRestBonusExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.getXpFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.hasActiveBattleQuest

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.isRestBonusQuestID

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.restBonusQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController"
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_RestBonusTooltip__itemsCache", 
    "_RestBonusTooltip__restBonusController", 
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

### gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltip._onLoading

- Kind: method
- Signature: (self, intCD, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/rest_bonus_tooltip.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltip"
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getEndTimestamp", 
    "getMultiplier", 
    "getResetTimestamp", 
    "setEndTimestamp", 
    "setMultiplier", 
    "setResetTimestamp"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/rest_bonus_tooltip_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.getEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/rest_bonus_tooltip_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.getMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/rest_bonus_tooltip_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.getResetTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/rest_bonus_tooltip_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.setEndTimestamp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/rest_bonus_tooltip_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.setMultiplier

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/rest_bonus_tooltip_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.setResetTimestamp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/rest_bonus_tooltip_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl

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

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings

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

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings", 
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

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings"
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings"
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings"
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings"
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.getActualXPFactor (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.getDailyResetTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.getRestBonusExpiryTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.getXpFactor (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.hasActiveBattleQuest (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.isRestBonusQuestID (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController — DECLARES_PROPERTY → gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.dailyXPFactor (Runtime property descriptor)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController — DECLARES_PROPERTY → gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.restBonusQuests (Runtime property descriptor)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.getEndTimestamp (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.getMultiplier (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.getResetTimestamp (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.setEndTimestamp (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.setMultiplier (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.setResetTimestamp (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltip — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltip — DECLARES_PROPERTY → gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tooltips.rest_bonus_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tooltips.rest_bonus_tooltip — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:00Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 54 relationships.
