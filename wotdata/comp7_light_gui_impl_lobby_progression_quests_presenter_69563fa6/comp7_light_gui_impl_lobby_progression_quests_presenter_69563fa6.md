# comp7_light.gui.impl.lobby.progression_quests_presenter runtime API

- Module: comp7_light.gui.impl.lobby.progression_quests_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:17Z
- Symbols: 206
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.progression_quests_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "Array", 
    "BattleQuestTooltip", 
    "BattleQuestsDoneTooltip", 
    "Comp7LightOverlapCtrlMixin", 
    "DailyQuestUIDataPacker", 
    "ExtendedTextTooltip", 
    "IComp7LightController", 
    "IComp7LightProgressionController", 
    "IEventsCache", 
    "IGlobalListener", 
    "ProgressionQuestsModel", 
    "ProgressionQuestsPresenter", 
    "R", 
    "TooltipPositionerMixin", 
    "ViewComponent", 
    "WidgetQuestModel", 
    "absolute_import", 
    "dependency", 
    "fillViewModelsArray", 
    "getComp7LightBonusPacker", 
    "getLastSeenQuestData", 
    "packMissionItem", 
    "packQuestBonuses", 
    "setLastSeenQuestData", 
    "showComp7LightProgressionView"
  ]
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getValue", 
    "invalidate", 
    "remove", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "slots", 
    "transaction"
  ], 
  "bases": [
    "typing.Iterable"
  ]
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.addArray

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.addBool

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.addMap

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.addNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.addReal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.addResource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.addString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.addViewModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.getValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.remove

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.removeValues

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.reserve

- Kind: method
- Signature: (self, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "capacity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Array.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Array", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestTooltip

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
    "_fillViewModel", 
    "_getRewardsSortKey", 
    "_getSettings"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip"
  ]
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestTooltip._fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/battle_quest_tooltip.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestTooltip._getRewardsSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/battle_quest_tooltip.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestTooltip._getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/battle_quest_tooltip.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BattleQuestsDoneTooltip__comp7LightController", 
    "_BattleQuestsDoneTooltip__onPollServerTime", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip._BattleQuestsDoneTooltip__onPollServerTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/battle_quests_done_tooltip.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/battle_quests_done_tooltip.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/battle_quests_done_tooltip.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip._onStatusTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/battle_quests_done_tooltip.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip._onStatusUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/battle_quests_done_tooltip.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip._updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/battle_quests_done_tooltip.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip"
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Comp7LightOverlapCtrlMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_onVisibleRouteChanged"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
  ]
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.Comp7LightOverlapCtrlMixin._onVisibleRouteChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.Comp7LightOverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "routeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.DailyQuestUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_resolveQuestIcon", 
    "eventsCache", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.BattleQuestUIDataPacker"
  ]
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.DailyQuestUIDataPacker._resolveQuestIcon

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.DailyQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.DailyQuestUIDataPacker.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.DailyQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ExtendedTextTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ExtendedTextTooltip__stringifyKwargs", 
    "_ExtendedTextTooltip__text", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.ExtendedTextTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ExtendedTextTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/tooltips/extended_text_tooltip.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ExtendedTextTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ExtendedTextTooltip"
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "getCurPoints", 
    "getCurrentStageData", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
    "getProgressionLevelsData", 
    "init", 
    "isEnabled", 
    "isFinished", 
    "onProgressPointsUpdated", 
    "onSettingsChanged", 
    "progressionToken", 
    "saveCurPoints", 
    "setSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.getCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.getCurrentStageData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.getPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.getProgessionPointsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.getProgressionLevelsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.isFinished

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.progressionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.saveCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache"
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache"
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache"
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache"
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache"
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getIsMissionsEnable", 
    "getQuests", 
    "getQuestsType", 
    "onMarkAsViewed", 
    "onMissionClick", 
    "setIsMissionsEnable", 
    "setQuests"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/progression_quests_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel.getIsMissionsEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/progression_quests_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/progression_quests_model.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel.getQuestsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/progression_quests_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel.setIsMissionsEnable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/progression_quests_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel.setQuests

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/progression_quests_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_ProgressionQuestsPresenter__comp7LightController", 
    "_ProgressionQuestsPresenter__comp7LightProgressionController", 
    "_ProgressionQuestsPresenter__eventsCache", 
    "_ProgressionQuestsPresenter__onMarkAsViewed", 
    "_ProgressionQuestsPresenter__onOpenProgression", 
    "_ProgressionQuestsPresenter__updateBattleQuestData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_rawUpdate", 
    "_updateViewModel", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "comp7_light.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7LightOverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter._ProgressionQuestsPresenter__onMarkAsViewed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_quests_presenter.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter._ProgressionQuestsPresenter__onOpenProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_quests_presenter.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter._ProgressionQuestsPresenter__updateBattleQuestData

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_quests_presenter.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_quests_presenter.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_quests_presenter.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_quests_presenter.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_quests_presenter.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_quests_presenter.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_quests_presenter.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter"
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.TooltipPositionerMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TooltipPositionerMixin__onWindowPositionChanged", 
    "createToolTip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged

- Kind: method
- Signature: (self, uniqueID, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.TooltipPositionerMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueID"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/tooltip_positioner.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.TooltipPositionerMixin.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.TooltipPositionerMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/tooltip_positioner.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent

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

### comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel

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

### comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.getCommonConditionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.getCountdown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.getMissionType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.getSpecialConditionIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.getSpecialConditionIdsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.setBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.setCommonConditionId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.setCountdown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.setMissionType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.setSpecialConditionIds

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel", 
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

### comp7_light.gui.impl.lobby.progression_quests_presenter.fillViewModelsArray

- Kind: function
- Signature: (viewModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "viewModels", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.getComp7LightBonusPacker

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
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/comp7_light_helpers/comp7_light_packers.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.getLastSeenQuestData

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/comp7_light_helpers/account_settings.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.packMissionItem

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

### comp7_light.gui.impl.lobby.progression_quests_presenter.packQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "bonuses", 
      "bonusPacker", 
      "order"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.setLastSeenQuestData

- Kind: function
- Signature: (questID, questData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "questID", 
      "questData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/comp7_light_helpers/account_settings.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_quests_presenter.showComp7LightProgressionView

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
    "filename": "comp7_light/scripts/client/comp7_light/gui/shared/event_dispatcher.py", 
    "first_line": 20, 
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

- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.addArray (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.addBool (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.addMap (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.addNumber (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.addReal (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.addResource (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.addString (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.addViewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.getValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.invalidate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.remove (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.removeValues (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.reserve (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.setArray (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.setBool (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.setMap (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.setNumber (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.setReal (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.setResource (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.setString (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.setViewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Array.transaction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Array — INHERITS → typing.Iterable (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestTooltip._fillViewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestTooltip._getRewardsSortKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestTooltip._getSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestTooltip — INHERITS → gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip._BattleQuestsDoneTooltip__onPollServerTime (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip._onStatusTick (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip._onStatusUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip._updateState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_quests_presenter.BattleQuestsDoneTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Comp7LightOverlapCtrlMixin — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.Comp7LightOverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.Comp7LightOverlapCtrlMixin — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter.DailyQuestUIDataPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.DailyQuestUIDataPacker._resolveQuestIcon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.DailyQuestUIDataPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.DailyQuestUIDataPacker.pack (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.DailyQuestUIDataPacker — INHERITS → gui.shared.missions.packers.events.BattleQuestUIDataPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ExtendedTextTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ExtendedTextTooltip — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_quests_presenter.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ExtendedTextTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.getCurPoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.getCurrentStageData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.getPrevPoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.getProgessionPointsData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.getProgressionData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.getProgressionLevelsData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.saveCurPoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.setSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.isEnabled (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.isFinished (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController.progressionToken (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IComp7LightProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getActionEntities (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getActions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getActiveQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getAffectedAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getAllEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getAllQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getBattleQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getBoosterAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getCompensation (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getCurrentEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getDailyQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getEconomicsAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getFutureEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getGroups (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getHiddenQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getItemAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getMotiveQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getPersonalMissions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getPremiumQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getProgressiveReward (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getQuestByID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getRankedQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getRentAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.start (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.stop (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.update (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.dailyQuests (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.isStarted (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.prefetcher (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.questsProgress (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache.waitForSync (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IGlobalListener — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IGlobalListener — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IGlobalListener — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IGlobalListener.startGlobalListening (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IGlobalListener — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel.getIsMissionsEnable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel.getQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel.getQuestsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel.setIsMissionsEnable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel.setQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter._ProgressionQuestsPresenter__onMarkAsViewed (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter._ProgressionQuestsPresenter__onOpenProgression (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter._ProgressionQuestsPresenter__updateBattleQuestData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter._rawUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter._updateViewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter — INHERITS → comp7_light.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7LightOverlapCtrlMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ProgressionQuestsPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter.TooltipPositionerMixin — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.TooltipPositionerMixin — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.TooltipPositionerMixin.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.TooltipPositionerMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._constructChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._getChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._getRoot (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._initChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._registerChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._setChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent.prepare (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent.dependencies (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent.dependents (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_quests_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.getBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.getBonusesType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.getCommonConditionId (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.getCountdown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.getMissionType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.getSpecialConditionIds (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.getSpecialConditionIdsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.setBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.setCommonConditionId (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.setCountdown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.setMissionType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel.setSpecialConditionIds (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_quests_presenter.WidgetQuestModel — INHERITS → gui.impl.gen.view_models.views.lobby.user_missions.common.base_quest_model.BaseQuestModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_quests_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:17Z | runtime_introspection | Read-only REPL inventory: 206 symbols and 207 relationships.
