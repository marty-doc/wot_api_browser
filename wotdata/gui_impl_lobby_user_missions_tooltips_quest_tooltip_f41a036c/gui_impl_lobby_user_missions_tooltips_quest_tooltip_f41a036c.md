# gui.impl.lobby.user_missions.tooltips.quest_tooltip runtime API

- Module: gui.impl.lobby.user_missions.tooltips.quest_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:33Z
- Symbols: 61
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.tooltips.quest_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BaseQuestTooltip", 
    "DailyQuestTooltip", 
    "IItemsCache", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "WeeklyQuestTooltip", 
    "WidgetQuestModel", 
    "absolute_import", 
    "dependency", 
    "packQuestBonusModel", 
    "weeklyBonusSortKey"
  ]
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_finalize", 
    "_getRewardsSortKey", 
    "_getSettings", 
    "_itemsCache", 
    "_onLoading", 
    "_packBonuses", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/quest_tooltip.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/quest_tooltip.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._getRewardsSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/quest_tooltip.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/quest_tooltip.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/quest_tooltip.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._packBonuses

- Kind: method
- Signature: (self, model, data, bonusPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "data", 
      "bonusPacker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/quest_tooltip.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip"
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.DailyQuestTooltip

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
    "_getRewardsSortKey", 
    "_getSettings"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip"
  ]
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.DailyQuestTooltip._getRewardsSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.DailyQuestTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/quest_tooltip.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.DailyQuestTooltip._getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.DailyQuestTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/quest_tooltip.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache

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

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache"
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache", 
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

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache", 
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

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache"
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache", 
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

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache", 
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

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache"
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl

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

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings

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

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings", 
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

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings"
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings"
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings"
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings"
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings"
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WeeklyQuestTooltip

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
    "_getRewardsSortKey", 
    "_getSettings"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip"
  ]
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WeeklyQuestTooltip._getRewardsSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WeeklyQuestTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/quest_tooltip.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WeeklyQuestTooltip._getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WeeklyQuestTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/quest_tooltip.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getBonuses", 
    "getBonusesType", 
    "getCommonConditionId", 
    "getCountdown", 
    "getMissionType", 
    "getSpecialConditionIds", 
    "getSpecialConditionIdsType", 
    "setBonuses", 
    "setCommonConditionId", 
    "setCountdown", 
    "setMissionType", 
    "setSpecialConditionIds"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.common.base_quest_model.BaseQuestModel"
  ]
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getCommonConditionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getCountdown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getMissionType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getSpecialConditionIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getSpecialConditionIdsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.setBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.setCommonConditionId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.setCountdown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.setMissionType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.setSpecialConditionIds

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.packQuestBonusModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "quest", 
      "packer", 
      "array", 
      "sortKey"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.weeklyBonusSortKey

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 77, 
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

- gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._getSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._packBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.DailyQuestTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.DailyQuestTooltip._getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.DailyQuestTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.DailyQuestTooltip._getSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.DailyQuestTooltip — INHERITS → gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WeeklyQuestTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.WeeklyQuestTooltip._getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WeeklyQuestTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.WeeklyQuestTooltip._getSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WeeklyQuestTooltip — INHERITS → gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getBonusesType (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getCommonConditionId (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getMissionType (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getSpecialConditionIds (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getSpecialConditionIdsType (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.setBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.setCommonConditionId (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.setCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.setMissionType (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.setSpecialConditionIds (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel — INHERITS → gui.impl.gen.view_models.views.lobby.user_missions.common.base_quest_model.BaseQuestModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:33Z | runtime_introspection | Read-only REPL inventory: 61 symbols and 61 relationships.
