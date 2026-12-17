# gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:58Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "HINTS_LEFT", 
    "HelpHintContext", 
    "HintData", 
    "HintPanelPlugin", 
    "HintPriority", 
    "IPlugin", 
    "LAST_DISPLAY_DAY", 
    "NUM_BATTLES", 
    "_HINT_DISPLAY_COUNT_AFTER_RESET", 
    "absolute_import", 
    "datetime", 
    "namedtuple", 
    "time_utils"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HINTS_LEFT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HelpHintContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMMANDER_CAMERA", 
    "DEV_MAPS", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MECHANICS", 
    "ROLE_HELP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

HintData(vKey, key, isKeyLong, messageLeft, messageRight, offsetX, offsetY, priority, reducedPanning, hintCtx, centeredMessage)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "centeredMessage", 
    "hintCtx", 
    "isKeyLong", 
    "key", 
    "messageLeft", 
    "messageRight", 
    "offsetX", 
    "offsetY", 
    "priority", 
    "reducedPanning", 
    "vKey"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new HintData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new HintData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.centeredMessage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.hintCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.isKeyLong

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.messageLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.messageRight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.offsetX

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.offsetY

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.priority

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.reducedPanning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.vKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getHint", 
    "_haveHintsLeft", 
    "_shouldDelayHideTimeout", 
    "_updateBattleCounterOnUsed", 
    "_updateCounterOnBattle", 
    "_updateCounterOnStart", 
    "_updateCounterOnUsed", 
    "isSuitable", 
    "setPeriod", 
    "updateMapping"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._getHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/hint_panel_plugin.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._haveHintsLeft

- Kind: method
- Signature: (setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "setting"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/hint_panel_plugin.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._shouldDelayHideTimeout

- Kind: method
- Signature: (activeHint, btnID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "activeHint", 
      "btnID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/hint_panel_plugin.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._updateBattleCounterOnUsed

- Kind: method
- Signature: (settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/hint_panel_plugin.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._updateCounterOnBattle

- Kind: method
- Signature: (cls, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setting"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/hint_panel_plugin.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._updateCounterOnStart

- Kind: method
- Signature: (setting, dayCoolDown, battleCoolDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "setting", 
      "dayCoolDown", 
      "battleCoolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/hint_panel_plugin.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._updateCounterOnUsed

- Kind: method
- Signature: (settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/hint_panel_plugin.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/hint_panel_plugin.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/hint_panel_plugin.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin.updateMapping

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/hint_panel_plugin.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPriority

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BATTLE_COMMUNICATION", 
    "DEV_MAPS", 
    "DYN_SQUAD", 
    "HELP", 
    "MAPBOX", 
    "PILLBOX", 
    "QUESTS", 
    "RADAR", 
    "RESERVES", 
    "SIEGE", 
    "TRAJECTORY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_parentObj", 
    "fini", 
    "init", 
    "parentObj", 
    "reset", 
    "setAllMarkersActive", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.init

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.parentObj

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.setAllMarkersActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.LAST_DISPLAY_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.NUM_BATTLES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin._HINT_DISPLAY_COUNT_AFTER_RESET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

datetime(year, month, day[, hour[, minute[, second[, microsecond[,tzinfo]]]]])

The year, month and day arguments are required. tzinfo may be None, or an
instance of a tzinfo subclass. The remaining arguments may be ints or longs.


Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "astimezone", 
    "combine", 
    "ctime", 
    "date", 
    "dst", 
    "fromtimestamp", 
    "hour", 
    "isoformat", 
    "max", 
    "microsecond", 
    "min", 
    "minute", 
    "now", 
    "replace", 
    "resolution", 
    "second", 
    "strptime", 
    "time", 
    "timetuple", 
    "timetz", 
    "tzinfo", 
    "tzname", 
    "utcfromtimestamp", 
    "utcnow", 
    "utcoffset", 
    "utctimetuple"
  ], 
  "bases": [
    "datetime.date"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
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

- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HelpHintContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.centeredMessage (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.hintCtx (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.isKeyLong (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.key (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.messageLeft (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.messageRight (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.offsetX (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.offsetY (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.priority (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.reducedPanning (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.vKey (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._haveHintsLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._shouldDelayHideTimeout (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._updateBattleCounterOnUsed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._updateCounterOnBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._updateCounterOnStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._updateCounterOnUsed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin.updateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin — INHERITS → gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPriority — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.setAllMarkersActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.parentObj (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime — INHERITS → datetime.date (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:58Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 39 relationships.
