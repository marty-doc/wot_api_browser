# gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter runtime API

- Module: gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:24Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BaseBlockPresenter", 
    "BaseMissionsBlockPresenter", 
    "DailyMissionItemPacker", 
    "TViewModel", 
    "absolute_import", 
    "getDailyMissionsBonusPacker", 
    "packQuestBonusModelAndTooltipData", 
    "typing"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_BaseBlockPresenter__onTabChange", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getTooltipData", 
    "_markQuestsAsVisited", 
    "_onLeaveTab", 
    "_onLoaded", 
    "_onSyncCompleted", 
    "createToolTip", 
    "createToolTipContent", 
    "eventsCache", 
    "gameSession", 
    "isInRequiredTab"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter._BaseBlockPresenter__onTabChange

- Kind: method
- Signature: (self, ume)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ume"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/base_block_presenter.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/base_block_presenter.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/base_block_presenter.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/base_block_presenter.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/base_block_presenter.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter._getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/base_block_presenter.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter._markQuestsAsVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/base_block_presenter.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter._onLeaveTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/base_block_presenter.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter._onLoaded

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/base_block_presenter.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter._onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/base_block_presenter.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/base_block_presenter.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/base_block_presenter.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter.isInRequiredTab

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_disableCompletedQuestAnimation", 
    "_fillMissionModel", 
    "_onLeaveTab"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter._disableCompletedQuestAnimation

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/base_missions_block_presenter.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter._fillMissionModel

- Kind: method
- Signature: (self, mm, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mm", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/base_missions_block_presenter.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter._onLeaveTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/base_missions_block_presenter.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.DailyMissionItemPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getFirstConditionModelFromQuestModel", 
    "packSpecificMissionItem"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.DailyMissionItemPacker._getFirstConditionModelFromQuestModel

- Kind: method
- Signature: (self, dailyQuestModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.DailyMissionItemPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dailyQuestModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/utils.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.DailyMissionItemPacker.packSpecificMissionItem

- Kind: method
- Signature: (self, model, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.DailyMissionItemPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/utils.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.getDailyMissionsBonusPacker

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
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.packQuestBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "packer", 
      "array", 
      "quest", 
      "tooltipData", 
      "questBonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 236, 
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

- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter._BaseBlockPresenter__onTabChange (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter._getTooltipData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter._markQuestsAsVisited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter._onLeaveTab (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter._onLoaded (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter.isInRequiredTab (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter — INHERITS → gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseBlockPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter._disableCompletedQuestAnimation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter._fillMissionModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter._onLeaveTab (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter — INHERITS → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.DailyMissionItemPacker — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.DailyMissionItemPacker._getFirstConditionModelFromQuestModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.DailyMissionItemPacker — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.DailyMissionItemPacker.packSpecificMissionItem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.DailyMissionItemPacker — INHERITS → gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:24Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 23 relationships.
