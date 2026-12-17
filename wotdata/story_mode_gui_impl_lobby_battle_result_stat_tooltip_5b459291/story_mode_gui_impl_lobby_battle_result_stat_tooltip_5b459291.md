# story_mode.gui.impl.lobby.battle_result_stat_tooltip runtime API

- Module: story_mode.gui.impl.lobby.battle_result_stat_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:10Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### story_mode.gui.impl.lobby.battle_result_stat_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BattleResultStatTooltip", 
    "BattleResultStatTooltipModel", 
    "DetailedStatModel", 
    "Optional", 
    "R", 
    "StatEnum", 
    "Tuple", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import"
  ]
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BattleResultStatTooltip__detailedStats", 
    "_BattleResultStatTooltip__fillViewModel", 
    "_BattleResultStatTooltip__infoList", 
    "_BattleResultStatTooltip__stat", 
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

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltip._BattleResultStatTooltip__fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/battle_result_stat_tooltip.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/battle_result_stat_tooltip.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltip"
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getDetailedStats", 
    "getDetailedStatsType", 
    "getInfoList", 
    "getInfoListType", 
    "getStat", 
    "setDetailedStats", 
    "setInfoList", 
    "setStat"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/battle_result_stat_tooltip_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel.getDetailedStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/battle_result_stat_tooltip_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel.getDetailedStatsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/battle_result_stat_tooltip_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel.getInfoList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/battle_result_stat_tooltip_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel.getInfoListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/battle_result_stat_tooltip_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel.getStat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/battle_result_stat_tooltip_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel.setDetailedStats

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/battle_result_stat_tooltip_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel.setInfoList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/battle_result_stat_tooltip_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel.setStat

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/battle_result_stat_tooltip_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.DetailedStatModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getText", 
    "getValue", 
    "setText", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.DetailedStatModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.DetailedStatModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/detailed_stat_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.DetailedStatModel.getText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.DetailedStatModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/detailed_stat_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.DetailedStatModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.DetailedStatModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/detailed_stat_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.DetailedStatModel.setText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.DetailedStatModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/detailed_stat_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.DetailedStatModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.DetailedStatModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/detailed_stat_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.StatEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ARMOR_USE", 
    "ASSIST", 
    "DAMAGE", 
    "KILLS", 
    "MISSIONS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl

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

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings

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

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings", 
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

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings"
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings"
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings"
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings"
}

### story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel._initialize (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel.getDetailedStats (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel.getDetailedStatsType (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel.getInfoList (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel.getInfoListType (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel.getStat (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel.setDetailedStats (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel.setInfoList (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel.setStat (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltip — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltip._BattleResultStatTooltip__fillViewModel (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltip — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltip._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltip — DECLARES_PROPERTY → story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltip.viewModel (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.BattleResultStatTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.DetailedStatModel — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.DetailedStatModel._initialize (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.DetailedStatModel — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.DetailedStatModel.getText (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.DetailedStatModel — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.DetailedStatModel.getValue (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.DetailedStatModel — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.DetailedStatModel.setText (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.DetailedStatModel — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.DetailedStatModel.setValue (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.DetailedStatModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.StatEnum — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings — DECLARES_METHOD → story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings.clear (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings.flags (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings.model (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings.proxy (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_stat_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:10Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 46 relationships.
