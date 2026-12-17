# tutorial.hints_manager runtime API

- Module: tutorial.hints_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:50Z
- Symbols: 121
- Resources: 0

## Runtime symbols

### tutorial.hints_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ClientTriggers", 
    "FunctionalConditions", 
    "GlobalStorage", 
    "HINT_SHOWN_STATUS", 
    "HintProps", 
    "HintsManager", 
    "HintsParser", 
    "HintsProxy", 
    "ISettingsCore", 
    "ITutorialLoader", 
    "OnceOnlyHints", 
    "_DESCRIPTOR_PATH", 
    "_MAX_ACTIVE_HINTS", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "listitems", 
    "logging", 
    "settings", 
    "viewitems", 
    "viewkeys"
  ]
}

### tutorial.hints_manager.ClientTriggers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addActiveHint", 
    "checkState", 
    "clear", 
    "getNeededStates", 
    "getNeededTriggersForComponent", 
    "isStateChanged", 
    "removeActiveHint", 
    "removeActiveHints", 
    "setStates", 
    "updateRealState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.hints_manager.ClientTriggers.addActiveHint

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ClientTriggers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.ClientTriggers.checkState

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ClientTriggers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.ClientTriggers.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ClientTriggers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.ClientTriggers.getNeededStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ClientTriggers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.ClientTriggers.getNeededTriggersForComponent

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ClientTriggers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.ClientTriggers.isStateChanged

- Kind: method
- Signature: (self, itemID, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ClientTriggers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemID", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.ClientTriggers.removeActiveHint

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ClientTriggers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.ClientTriggers.removeActiveHints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ClientTriggers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.ClientTriggers.setStates

- Kind: method
- Signature: (self, hints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ClientTriggers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.ClientTriggers.updateRealState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ClientTriggers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemID", 
      "state", 
      "newStateValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.FunctionalConditions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "allConditionsOk", 
    "evaluateWithAND", 
    "evaluateWithOR", 
    "isConditionActive"
  ], 
  "bases": [
    "tutorial.control.TutorialProxyHolder"
  ]
}

### tutorial.hints_manager.FunctionalConditions.allConditionsOk

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.FunctionalConditions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.FunctionalConditions.evaluateWithAND

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.FunctionalConditions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.FunctionalConditions.evaluateWithOR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.FunctionalConditions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.FunctionalConditions.isConditionActive

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.FunctionalConditions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.GlobalStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_GlobalStorage__default", 
    "_GlobalStorage__storage", 
    "all", 
    "attribute", 
    "clearFlags", 
    "getValue", 
    "onSetValue", 
    "setFlags", 
    "setValue", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.hints_manager.GlobalStorage.all

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.GlobalStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.GlobalStorage.clearFlags

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.GlobalStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.GlobalStorage.getValue

- Kind: method
- Signature: (cls, attribute)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.GlobalStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "attribute"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.GlobalStorage.setFlags

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.GlobalStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.GlobalStorage.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.GlobalStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "attribute", 
      "value", 
      "showImmediately"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.GlobalStorage.value

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.GlobalStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HINT_SHOWN_STATUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### tutorial.hints_manager.HintProps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

HintProps(uniqueID, hintID, itemID, text, hasBox, arrow, padding, updateRuntime, hideImmediately, checkViewArea)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "arrow", 
    "checkViewArea", 
    "hasBox", 
    "hideImmediately", 
    "hintID", 
    "itemID", 
    "padding", 
    "text", 
    "uniqueID", 
    "updateRuntime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### tutorial.hints_manager.HintProps._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintProps", 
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

### tutorial.hints_manager.HintProps._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new HintProps object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintProps", 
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

### tutorial.hints_manager.HintProps._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new HintProps object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintProps", 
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

### tutorial.hints_manager.HintProps.arrow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.HintProps"
}

### tutorial.hints_manager.HintProps.checkViewArea

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.HintProps"
}

### tutorial.hints_manager.HintProps.hasBox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.HintProps"
}

### tutorial.hints_manager.HintProps.hideImmediately

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.HintProps"
}

### tutorial.hints_manager.HintProps.hintID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.HintProps"
}

### tutorial.hints_manager.HintProps.itemID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.HintProps"
}

### tutorial.hints_manager.HintProps.padding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.HintProps"
}

### tutorial.hints_manager.HintProps.text

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.HintProps"
}

### tutorial.hints_manager.HintProps.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.HintProps"
}

### tutorial.hints_manager.HintProps.updateRuntime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.HintProps"
}

### tutorial.hints_manager.HintsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_HintsManager__activeHints", 
    "_HintsManager__checkConditions", 
    "_HintsManager__filterByConditionId", 
    "_HintsManager__filterByLimitedUIRule", 
    "_HintsManager__filterConditions", 
    "_HintsManager__getActiveHintIdByItemId", 
    "_HintsManager__hideHint", 
    "_HintsManager__hintsWithClientTriggers", 
    "_HintsManager__loadHintsData", 
    "_HintsManager__onGUIInput", 
    "_HintsManager__onGUILoaded", 
    "_HintsManager__onGlobalConditionValueChanged", 
    "_HintsManager__onImportantHintShowing", 
    "_HintsManager__onItemEnabledChanged", 
    "_HintsManager__onItemFound", 
    "_HintsManager__onItemLost", 
    "_HintsManager__onItemVisibleChanged", 
    "_HintsManager__onSettingsChanged", 
    "_HintsManager__onUpdateTutorialHints", 
    "_HintsManager__postponedHints", 
    "_HintsManager__setTriggeredComponents", 
    "_HintsManager__settingsCore", 
    "_HintsManager__showHint", 
    "_HintsManager__startSettingsListening", 
    "_HintsManager__stopOnceOnlyHint", 
    "_HintsManager__stopSettingsListening", 
    "_HintsManager__tryPushPostponed", 
    "_HintsManager__tutorialLoader", 
    "_HintsManager__updateItemState", 
    "_data", 
    "_gui", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.hints_manager.HintsManager._HintsManager__checkConditions

- Kind: method
- Signature: (hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "hint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__filterByConditionId

- Kind: method
- Signature: (condition, conditionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "condition", 
      "conditionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__filterByLimitedUIRule

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "condition", 
      "conditionId", 
      "arguments"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__filterConditions

- Kind: method
- Signature: (conditions, filterFunction, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "conditions", 
      "filterFunction"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__getActiveHintIdByItemId

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__hideHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemID", 
      "hintID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__loadHintsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__onGUIInput

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__onGUILoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__onGlobalConditionValueChanged

- Kind: method
- Signature: (self, conditionId, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "conditionId", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__onImportantHintShowing

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__onItemEnabledChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__onItemFound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemID", 
      "silent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__onItemLost

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__onItemVisibleChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__onUpdateTutorialHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "conditionId", 
      "state", 
      "arguments"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__setTriggeredComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__showHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hint", 
      "silent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__startSettingsListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__stopOnceOnlyHint

- Kind: method
- Signature: (self, itemID, hintID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemID", 
      "hintID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__stopSettingsListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__tryPushPostponed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager._HintsManager__updateItemState

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsManager.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.hints_manager.HintsParser.parse

- Kind: method
- Signature: (filePath, excludedHints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "filePath", 
      "excludedHints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/parsers/__init__.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_HintsProxy__load", 
    "_HintsProxy__onAppInitialized", 
    "_HintsProxy__onImportantHintShowing", 
    "_HintsProxy__onItemFound", 
    "_HintsProxy__onItemLost", 
    "_HintsProxy__onTriggerActivated", 
    "_HintsProxy__onUpdateTutorialHints", 
    "fini", 
    "hideHint", 
    "init", 
    "showHint"
  ], 
  "bases": [
    "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
  ]
}

### tutorial.hints_manager.HintsProxy._HintsProxy__load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/hints/proxy.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsProxy._HintsProxy__onAppInitialized

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/hints/proxy.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsProxy._HintsProxy__onImportantHintShowing

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/hints/proxy.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsProxy._HintsProxy__onItemFound

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/hints/proxy.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsProxy._HintsProxy__onItemLost

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/hints/proxy.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsProxy._HintsProxy__onTriggerActivated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/hints/proxy.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsProxy._HintsProxy__onUpdateTutorialHints

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/hints/proxy.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsProxy.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/hints/proxy.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsProxy.hideHint

- Kind: method
- Signature: (self, hintID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hintID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/hints/proxy.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsProxy.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/hints/proxy.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.HintsProxy.showHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.HintsProxy", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "props", 
      "ignoreOutsideClick", 
      "silent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/tutorial/gui/Scaleform/hints/proxy.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.ISettingsCore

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

### tutorial.hints_manager.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ISettingsCore", 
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

### tutorial.hints_manager.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ISettingsCore", 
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

### tutorial.hints_manager.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ISettingsCore", 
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

### tutorial.hints_manager.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ISettingsCore", 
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

### tutorial.hints_manager.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ISettingsCore", 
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

### tutorial.hints_manager.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ISettingsCore", 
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

### tutorial.hints_manager.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ISettingsCore", 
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

### tutorial.hints_manager.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ISettingsCore", 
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

### tutorial.hints_manager.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ISettingsCore", 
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

### tutorial.hints_manager.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ISettingsCore", 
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

### tutorial.hints_manager.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

### tutorial.hints_manager.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

### tutorial.hints_manager.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ISettingsCore", 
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

### tutorial.hints_manager.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

### tutorial.hints_manager.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ISettingsCore", 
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

### tutorial.hints_manager.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ISettingsCore", 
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

### tutorial.hints_manager.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ISettingsCore", 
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

### tutorial.hints_manager.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

### tutorial.hints_manager.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ISettingsCore", 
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

### tutorial.hints_manager.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

### tutorial.hints_manager.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ISettingsCore", 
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

### tutorial.hints_manager.ITutorialLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "fini", 
    "gui", 
    "hintsManager", 
    "init", 
    "isRunning", 
    "isTutorialStopped", 
    "refuse", 
    "run", 
    "stop", 
    "tutorial", 
    "tutorialID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.hints_manager.ITutorialLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.ITutorialLoader.gui

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.ITutorialLoader"
}

### tutorial.hints_manager.ITutorialLoader.hintsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.ITutorialLoader"
}

### tutorial.hints_manager.ITutorialLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.ITutorialLoader.isRunning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.ITutorialLoader"
}

### tutorial.hints_manager.ITutorialLoader.isTutorialStopped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.ITutorialLoader.refuse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.ITutorialLoader.run

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ITutorialLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settingsID", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.ITutorialLoader.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.hints_manager.ITutorialLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "restore"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.ITutorialLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.ITutorialLoader"
}

### tutorial.hints_manager.ITutorialLoader.tutorialID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.ITutorialLoader"
}

### tutorial.hints_manager.OnceOnlyHints

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "ACCOUNT_BUTTON_HINT", 
    "ACHIEVEMENTS_HANGAR_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT_SMALL", 
    "AMMUNITION_FILTER_HINT", 
    "ANIMATED_DOGTAG_HANGAR_HINT", 
    "ANIMATED_DOGTAG_PROFILE_HINT", 
    "BADGE_PAGE_NEW_SUFFIX_BADGE_HINT", 
    "BATTLE_MATTERS_ENTRY_POINT_BUTTON_HINT", 
    "BATTLE_MATTERS_FIGHT_BUTTON_HINT", 
    "BATTLE_ROYALE_DYNAMIC_PLATOON_SUB_MODE_HINT", 
    "BATTLE_SESSION_UP_BUTTON_TOURNAMENT_HINT", 
    "BLUEPRINTS_RESEARCH_BUTTON_HINT", 
    "BLUEPRINTS_RESEARCH_CONVERT_BUTTON_HINT", 
    "BLUEPRINTS_SWITCHBUTTON_HINT", 
    "BLUEPRINTS_TECHTREE_CONVERT_BUTTON_HINT", 
    "BLUEPRINT_SCREEN_CONVERT_FRAGMENT_HINT", 
    "C11N_AUTOPROLONGATION_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_BUTTON_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_BUTTON_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_HINT", 
    "C11N_VEHICLE_LIST_HINT", 
    "COMPARE_MODIFICATIONS_PANEL_HINT", 
    "COMPARE_SPECIALIZATION_BUTTON_HINT", 
    "CREW_BOOKS_MENTORING_LICENSE_HINT", 
    "CREW_BOOKS_POST_PROGRESSION_HINT", 
    "CREW_OPERATION_BTN_HINT", 
    "CUSTOMIZATION_SLOTS_HINT", 
    "DOGTAG_HANGAR_HINT", 
    "DOGTAG_PROFILE_HINT", 
    "EPIC_RESERVES_SLOT_HINT", 
    "FALLOUT_QUESTS_TAB", 
    "FL_SCENARIO_HINT", 
    "FL_SCENARIO_HINT_SMALL", 
    "HANGAR_HAVE_NEW_BADGE_HINT", 
    "HANGAR_HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HANGAR_MANUAL_HINT", 
    "HAVE_NEW_BADGE_HINT", 
    "HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HERO_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "HOLD_SHEET_HINT", 
    "MAPS_TRAINING_NEWBIE_HINT", 
    "MODERNIZED_SETUP_TAB_HINT", 
    "MODE_SELECTOR_WIDGETS_BTN_HINT", 
    "NEW_C11N_SECTION_HINT", 
    "OPT_DEV_DRAG_AND_DROP_HINT", 
    "PAUSE_HINT", 
    "PERSONAL_TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "PLATOON_BTN_HINT", 
    "RESEARCH_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "SESSION_STATS_OPEN_BTN_HINT", 
    "SESSION_STATS_SETTINGS_BTN_HINT", 
    "SHOP_TRADE_IN_HINT", 
    "SOUND_BUTTONEX_HINT", 
    "SUMMARY_CUSTOMIZATION_BUTTON_HINT", 
    "SWITCH_EQUIPMENT_AUXILIARY_LOADOUT_HINT", 
    "SWITCH_EQUIPMENT_ESSENTIALS_LOADOUT_HINT", 
    "TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VDAY_DIFFICULTY_HINT", 
    "VEHICLE_C11N_FILTER_HINT", 
    "VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VEHICLE_PREVIEW_MODULES_BUTTON_HINT", 
    "VEHICLE_PREVIEW_POST_PROGRESSION_BUTTON_HINT", 
    "VEH_COMPARE_CONFIG_HINT", 
    "WOTPLUS_HANGAR_HINT", 
    "WOTPLUS_PROFILE_HINT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### tutorial.hints_manager._DESCRIPTOR_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### tutorial.hints_manager._MAX_ACTIVE_HINTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### tutorial.hints_manager._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### tutorial.hints_manager.listitems

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.hints_manager.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### tutorial.hints_manager.viewkeys

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- tutorial.hints_manager.ClientTriggers — DECLARES_METHOD → tutorial.hints_manager.ClientTriggers.addActiveHint (Runtime class dictionary)
- tutorial.hints_manager.ClientTriggers — DECLARES_METHOD → tutorial.hints_manager.ClientTriggers.checkState (Runtime class dictionary)
- tutorial.hints_manager.ClientTriggers — DECLARES_METHOD → tutorial.hints_manager.ClientTriggers.clear (Runtime class dictionary)
- tutorial.hints_manager.ClientTriggers — DECLARES_METHOD → tutorial.hints_manager.ClientTriggers.getNeededStates (Runtime class dictionary)
- tutorial.hints_manager.ClientTriggers — DECLARES_METHOD → tutorial.hints_manager.ClientTriggers.getNeededTriggersForComponent (Runtime class dictionary)
- tutorial.hints_manager.ClientTriggers — DECLARES_METHOD → tutorial.hints_manager.ClientTriggers.isStateChanged (Runtime class dictionary)
- tutorial.hints_manager.ClientTriggers — DECLARES_METHOD → tutorial.hints_manager.ClientTriggers.removeActiveHint (Runtime class dictionary)
- tutorial.hints_manager.ClientTriggers — DECLARES_METHOD → tutorial.hints_manager.ClientTriggers.removeActiveHints (Runtime class dictionary)
- tutorial.hints_manager.ClientTriggers — DECLARES_METHOD → tutorial.hints_manager.ClientTriggers.setStates (Runtime class dictionary)
- tutorial.hints_manager.ClientTriggers — DECLARES_METHOD → tutorial.hints_manager.ClientTriggers.updateRealState (Runtime class dictionary)
- tutorial.hints_manager.ClientTriggers — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.hints_manager.FunctionalConditions — DECLARES_METHOD → tutorial.hints_manager.FunctionalConditions.allConditionsOk (Runtime class dictionary)
- tutorial.hints_manager.FunctionalConditions — DECLARES_METHOD → tutorial.hints_manager.FunctionalConditions.evaluateWithAND (Runtime class dictionary)
- tutorial.hints_manager.FunctionalConditions — DECLARES_METHOD → tutorial.hints_manager.FunctionalConditions.evaluateWithOR (Runtime class dictionary)
- tutorial.hints_manager.FunctionalConditions — DECLARES_METHOD → tutorial.hints_manager.FunctionalConditions.isConditionActive (Runtime class dictionary)
- tutorial.hints_manager.FunctionalConditions — INHERITS → tutorial.control.TutorialProxyHolder (Runtime class __bases__)
- tutorial.hints_manager.GlobalStorage — DECLARES_METHOD → tutorial.hints_manager.GlobalStorage.all (Runtime class dictionary)
- tutorial.hints_manager.GlobalStorage — DECLARES_METHOD → tutorial.hints_manager.GlobalStorage.clearFlags (Runtime class dictionary)
- tutorial.hints_manager.GlobalStorage — DECLARES_METHOD → tutorial.hints_manager.GlobalStorage.getValue (Runtime class dictionary)
- tutorial.hints_manager.GlobalStorage — DECLARES_METHOD → tutorial.hints_manager.GlobalStorage.setFlags (Runtime class dictionary)
- tutorial.hints_manager.GlobalStorage — DECLARES_METHOD → tutorial.hints_manager.GlobalStorage.setValue (Runtime class dictionary)
- tutorial.hints_manager.GlobalStorage — DECLARES_METHOD → tutorial.hints_manager.GlobalStorage.value (Runtime class dictionary)
- tutorial.hints_manager.GlobalStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.hints_manager.HintProps — DECLARES_METHOD → tutorial.hints_manager.HintProps._asdict (Runtime class dictionary)
- tutorial.hints_manager.HintProps — DECLARES_METHOD → tutorial.hints_manager.HintProps._make (Runtime class dictionary)
- tutorial.hints_manager.HintProps — DECLARES_METHOD → tutorial.hints_manager.HintProps._replace (Runtime class dictionary)
- tutorial.hints_manager.HintProps — DECLARES_PROPERTY → tutorial.hints_manager.HintProps.arrow (Runtime property descriptor)
- tutorial.hints_manager.HintProps — DECLARES_PROPERTY → tutorial.hints_manager.HintProps.checkViewArea (Runtime property descriptor)
- tutorial.hints_manager.HintProps — DECLARES_PROPERTY → tutorial.hints_manager.HintProps.hasBox (Runtime property descriptor)
- tutorial.hints_manager.HintProps — DECLARES_PROPERTY → tutorial.hints_manager.HintProps.hideImmediately (Runtime property descriptor)
- tutorial.hints_manager.HintProps — DECLARES_PROPERTY → tutorial.hints_manager.HintProps.hintID (Runtime property descriptor)
- tutorial.hints_manager.HintProps — DECLARES_PROPERTY → tutorial.hints_manager.HintProps.itemID (Runtime property descriptor)
- tutorial.hints_manager.HintProps — DECLARES_PROPERTY → tutorial.hints_manager.HintProps.padding (Runtime property descriptor)
- tutorial.hints_manager.HintProps — DECLARES_PROPERTY → tutorial.hints_manager.HintProps.text (Runtime property descriptor)
- tutorial.hints_manager.HintProps — DECLARES_PROPERTY → tutorial.hints_manager.HintProps.uniqueID (Runtime property descriptor)
- tutorial.hints_manager.HintProps — DECLARES_PROPERTY → tutorial.hints_manager.HintProps.updateRuntime (Runtime property descriptor)
- tutorial.hints_manager.HintProps — INHERITS → __builtin__.tuple (Runtime class __bases__)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__checkConditions (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__filterByConditionId (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__filterByLimitedUIRule (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__filterConditions (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__getActiveHintIdByItemId (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__hideHint (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__loadHintsData (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__onGUIInput (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__onGUILoaded (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__onGlobalConditionValueChanged (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__onImportantHintShowing (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__onItemEnabledChanged (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__onItemFound (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__onItemLost (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__onItemVisibleChanged (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__onSettingsChanged (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__onUpdateTutorialHints (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__setTriggeredComponents (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__showHint (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__startSettingsListening (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__stopOnceOnlyHint (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__stopSettingsListening (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__tryPushPostponed (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager._HintsManager__updateItemState (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager.start (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — DECLARES_METHOD → tutorial.hints_manager.HintsManager.stop (Runtime class dictionary)
- tutorial.hints_manager.HintsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.hints_manager.HintsParser — DECLARES_METHOD → tutorial.hints_manager.HintsParser.parse (Runtime class dictionary)
- tutorial.hints_manager.HintsParser — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.hints_manager.HintsProxy — DECLARES_METHOD → tutorial.hints_manager.HintsProxy._HintsProxy__load (Runtime class dictionary)
- tutorial.hints_manager.HintsProxy — DECLARES_METHOD → tutorial.hints_manager.HintsProxy._HintsProxy__onAppInitialized (Runtime class dictionary)
- tutorial.hints_manager.HintsProxy — DECLARES_METHOD → tutorial.hints_manager.HintsProxy._HintsProxy__onImportantHintShowing (Runtime class dictionary)
- tutorial.hints_manager.HintsProxy — DECLARES_METHOD → tutorial.hints_manager.HintsProxy._HintsProxy__onItemFound (Runtime class dictionary)
- tutorial.hints_manager.HintsProxy — DECLARES_METHOD → tutorial.hints_manager.HintsProxy._HintsProxy__onItemLost (Runtime class dictionary)
- tutorial.hints_manager.HintsProxy — DECLARES_METHOD → tutorial.hints_manager.HintsProxy._HintsProxy__onTriggerActivated (Runtime class dictionary)
- tutorial.hints_manager.HintsProxy — DECLARES_METHOD → tutorial.hints_manager.HintsProxy._HintsProxy__onUpdateTutorialHints (Runtime class dictionary)
- tutorial.hints_manager.HintsProxy — DECLARES_METHOD → tutorial.hints_manager.HintsProxy.fini (Runtime class dictionary)
- tutorial.hints_manager.HintsProxy — DECLARES_METHOD → tutorial.hints_manager.HintsProxy.hideHint (Runtime class dictionary)
- tutorial.hints_manager.HintsProxy — DECLARES_METHOD → tutorial.hints_manager.HintsProxy.init (Runtime class dictionary)
- tutorial.hints_manager.HintsProxy — DECLARES_METHOD → tutorial.hints_manager.HintsProxy.showHint (Runtime class dictionary)
- tutorial.hints_manager.HintsProxy — INHERITS → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy (Runtime class __bases__)
- tutorial.hints_manager.ISettingsCore — DECLARES_METHOD → tutorial.hints_manager.ISettingsCore.applySetting (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore — DECLARES_METHOD → tutorial.hints_manager.ISettingsCore.applySettings (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore — DECLARES_METHOD → tutorial.hints_manager.ISettingsCore.applyStorages (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore — DECLARES_METHOD → tutorial.hints_manager.ISettingsCore.clear (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore — DECLARES_METHOD → tutorial.hints_manager.ISettingsCore.clearStorages (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore — DECLARES_METHOD → tutorial.hints_manager.ISettingsCore.confirmChanges (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore — DECLARES_METHOD → tutorial.hints_manager.ISettingsCore.fini (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore — DECLARES_METHOD → tutorial.hints_manager.ISettingsCore.getApplyMethod (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore — DECLARES_METHOD → tutorial.hints_manager.ISettingsCore.getSetting (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore — DECLARES_METHOD → tutorial.hints_manager.ISettingsCore.init (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore — DECLARES_METHOD → tutorial.hints_manager.ISettingsCore.isSettingChanged (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore — DECLARES_METHOD → tutorial.hints_manager.ISettingsCore.packSettings (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore — DECLARES_METHOD → tutorial.hints_manager.ISettingsCore.previewSetting (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore — DECLARES_METHOD → tutorial.hints_manager.ISettingsCore.revertSettings (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore — DECLARES_METHOD → tutorial.hints_manager.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore — DECLARES_METHOD → tutorial.hints_manager.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore — DECLARES_PROPERTY → tutorial.hints_manager.ISettingsCore.interfaceScale (Runtime property descriptor)
- tutorial.hints_manager.ISettingsCore — DECLARES_PROPERTY → tutorial.hints_manager.ISettingsCore.isReady (Runtime property descriptor)
- tutorial.hints_manager.ISettingsCore — DECLARES_PROPERTY → tutorial.hints_manager.ISettingsCore.options (Runtime property descriptor)
- tutorial.hints_manager.ISettingsCore — DECLARES_PROPERTY → tutorial.hints_manager.ISettingsCore.serverSettings (Runtime property descriptor)
- tutorial.hints_manager.ISettingsCore — DECLARES_PROPERTY → tutorial.hints_manager.ISettingsCore.storages (Runtime property descriptor)
- tutorial.hints_manager.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.hints_manager.ITutorialLoader — DECLARES_METHOD → tutorial.hints_manager.ITutorialLoader.fini (Runtime class dictionary)
- tutorial.hints_manager.ITutorialLoader — DECLARES_METHOD → tutorial.hints_manager.ITutorialLoader.init (Runtime class dictionary)
- tutorial.hints_manager.ITutorialLoader — DECLARES_METHOD → tutorial.hints_manager.ITutorialLoader.isTutorialStopped (Runtime class dictionary)
- tutorial.hints_manager.ITutorialLoader — DECLARES_METHOD → tutorial.hints_manager.ITutorialLoader.refuse (Runtime class dictionary)
- tutorial.hints_manager.ITutorialLoader — DECLARES_METHOD → tutorial.hints_manager.ITutorialLoader.run (Runtime class dictionary)
- tutorial.hints_manager.ITutorialLoader — DECLARES_METHOD → tutorial.hints_manager.ITutorialLoader.stop (Runtime class dictionary)
- tutorial.hints_manager.ITutorialLoader — DECLARES_PROPERTY → tutorial.hints_manager.ITutorialLoader.gui (Runtime property descriptor)
- tutorial.hints_manager.ITutorialLoader — DECLARES_PROPERTY → tutorial.hints_manager.ITutorialLoader.hintsManager (Runtime property descriptor)
- tutorial.hints_manager.ITutorialLoader — DECLARES_PROPERTY → tutorial.hints_manager.ITutorialLoader.isRunning (Runtime property descriptor)
- tutorial.hints_manager.ITutorialLoader — DECLARES_PROPERTY → tutorial.hints_manager.ITutorialLoader.tutorial (Runtime property descriptor)
- tutorial.hints_manager.ITutorialLoader — DECLARES_PROPERTY → tutorial.hints_manager.ITutorialLoader.tutorialID (Runtime property descriptor)
- tutorial.hints_manager.ITutorialLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.hints_manager.OnceOnlyHints — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- tutorial.hints_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- tutorial.hints_manager — IMPORTS → helpers.dependency (Runtime module namespace reference)
- tutorial.hints_manager — IMPORTS → logging (Runtime module namespace reference)
- tutorial.hints_manager — IMPORTS → tutorial.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:50Z | runtime_introspection | Read-only REPL inventory: 121 symbols and 117 relationships.
