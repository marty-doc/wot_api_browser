# tutorial.doc_loader.sub_parsers runtime API

- Module: tutorial.doc_loader.sub_parsers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:46Z
- Symbols: 121
- Resources: 0

## Runtime symbols

### tutorial.doc_loader.sub_parsers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 123, 
  "attribute_names": [
    "ACTION_TAGS", 
    "CUSTOM_VARS_PARERS", 
    "ConditionTags", 
    "GuiEventType", 
    "LAYER_NAMES", 
    "LOG_ERROR", 
    "SOUND_EVENT", 
    "_AVAILABLE_DIRECTIONS", 
    "_ArrowProps", 
    "_BASE_CONDITION_TAGS", 
    "_BASE_EFFECT_TAGS", 
    "_BASE_ENTITY_PARSERS", 
    "_COND_STATE", 
    "_CheckedComponentState", 
    "_DIALOG_SUB_PARERS", 
    "_EFFECT_TAGS", 
    "_EFFECT_TYPE", 
    "_ENTITY_PARSERS", 
    "_GAME_ITEM_CONDITION_SET", 
    "_GAME_ITEM_CONDITION_TAGS", 
    "_Padding", 
    "_TRIGGER_SUB_PARSERS", 
    "_WINDOW_SUB_PARERS", 
    "_conditions", 
    "_getClass", 
    "_parseConditions", 
    "_parseDialog", 
    "_parseEffect", 
    "_parseEffectTriggeredCondition", 
    "_parseGuiItem", 
    "_parseMessage", 
    "_parseNeededState", 
    "_parseOneState", 
    "_parseWindow", 
    "_readAction", 
    "_readActivateEffectSection", 
    "_readAsBoosterSection", 
    "_readAsDictSection", 
    "_readAsEquipmentSection", 
    "_readAsIntSequence", 
    "_readAsItemSection", 
    "_readAsItemsDict", 
    "_readAsListSection", 
    "_readAsStringSection", 
    "_readAsVehItemNameSection", 
    "_readAsVehTypeNameSection", 
    "_readClassCondition", 
    "_readClickAction", 
    "_readClickOutsideAction", 
    "_readCloseHintSection", 
    "_readCloseViewEffectSection", 
    "_readComplexCondition", 
    "_readComplexConditionAnd", 
    "_readComplexConditionOr", 
    "_readComponentOnSceneCondition", 
    "_readConnectedItemCondition", 
    "_readCurrentSceneCondition", 
    "_readDeactivateEffectSection", 
    "_readDisableAction", 
    "_readEffectNotTriggeredCondition", 
    "_readEffectTriggeredCondition", 
    "_readEffectsGroupSection", 
    "_readEnableAction", 
    "_readEscapeAction", 
    "_readFlagCondition", 
    "_readGameAttribute", 
    "_readGameItemCondition", 
    "_readGlobalActivateEffectSection", 
    "_readGlobalDeactivateEffectSection", 
    "_readGlobalFlagCondition", 
    "_readGoSceneSection", 
    "_readGuiItemCriteria", 
    "_readGuiItemPropertiesEffectSection", 
    "_readGuiItemViewCriteria", 
    "_readInvokeGuiCmdSection", 
    "_readPlayAnimationEffectSection", 
    "_readPlaySoundEffectSection", 
    "_readRemoveActionSection", 
    "_readRunTriggerEffectSection", 
    "_readSelectVehicleInHangarSection", 
    "_readServiceCondition", 
    "_readSetActionSection", 
    "_readSetAllowedToFightEffectSection", 
    "_readSetGuiItemCriteria", 
    "_readSetVarSection", 
    "_readShowDialogSection", 
    "_readShowHintSection", 
    "_readShowWindowSection", 
    "_readVarCondition", 
    "_readViewPresentCondition", 
    "_readWindowOnSceneCondition", 
    "_setReadGuiItemViewCriteria", 
    "_xml", 
    "absolute_import", 
    "effects", 
    "importlib", 
    "makeSimpleEffectReader", 
    "namedtuple", 
    "nations", 
    "parseAction", 
    "parseActions", 
    "parseBonus", 
    "parseEntity", 
    "parseHint", 
    "parseID", 
    "parseTrigger", 
    "parseVarSet", 
    "partial", 
    "readConditions", 
    "readValidateVarTriggerSection", 
    "readValues", 
    "readVarValue", 
    "resource_helper", 
    "setConditionsParsers", 
    "setDialogsParsers", 
    "setEffectsParsers", 
    "setEntitiesParsers", 
    "setTriggersParsers", 
    "setWindowsParsers", 
    "translation", 
    "tut_conditions", 
    "tutorial_chapter", 
    "vehicles"
  ]
}

### tutorial.doc_loader.sub_parsers.ConditionTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.doc_loader.sub_parsers.GuiEventType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLICK", 
    "CLICK_OUTSIDE", 
    "DISABLE", 
    "ENABLE", 
    "ENABLED_CHANGE", 
    "ESC", 
    "VISIBLE_CHANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.doc_loader.sub_parsers.LAYER_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "DIALOGS", 
    "FOCUS_ORDER", 
    "FULLSCREEN_WINDOWS", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "LAYER_ORDER", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUBVIEW", 
    "SYSTEM_MESSAGES", 
    "TOOL_TIPS", 
    "TOP_SUB_VIEW", 
    "UNDEFINED", 
    "VIEWS", 
    "WAITING", 
    "WINDOWS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.doc_loader.sub_parsers.LOG_ERROR

- Kind: function
- Signature: (msg, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/logger.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers.SOUND_EVENT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ANIMATION_STARTED", 
    "HINT_SHOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.doc_loader.sub_parsers._ArrowProps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ArrowProps(direction, loop, positionValue, textPadding)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "direction", 
    "loop", 
    "positionValue", 
    "textPadding"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### tutorial.doc_loader.sub_parsers._ArrowProps._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.sub_parsers._ArrowProps", 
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

### tutorial.doc_loader.sub_parsers._ArrowProps._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ArrowProps object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.sub_parsers._ArrowProps", 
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

### tutorial.doc_loader.sub_parsers._ArrowProps._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ArrowProps object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.sub_parsers._ArrowProps", 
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

### tutorial.doc_loader.sub_parsers._ArrowProps.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.sub_parsers._ArrowProps"
}

### tutorial.doc_loader.sub_parsers._ArrowProps.loop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.sub_parsers._ArrowProps"
}

### tutorial.doc_loader.sub_parsers._ArrowProps.positionValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.sub_parsers._ArrowProps"
}

### tutorial.doc_loader.sub_parsers._ArrowProps.textPadding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.sub_parsers._ArrowProps"
}

### tutorial.doc_loader.sub_parsers._COND_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ACTIVE", 
    "CREW_HAS_ANY_SKILL", 
    "EQUALS", 
    "GAME_ITEM_RELATE_STATE", 
    "GAME_ITEM_SIMPLE_STATE", 
    "HAS_OPTIONAL_DEVICES", 
    "HAS_REGULAR_CONSUMABLES", 
    "INSTALLED", 
    "IN_INVENTORY", 
    "LEVEL", 
    "MAY_INSTALL", 
    "MONEY_ENOUGH", 
    "PREMIUM", 
    "RANGE", 
    "SELECTED", 
    "UNDEFINED", 
    "UNLOCKED", 
    "XP_ENOUGH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.doc_loader.sub_parsers._CheckedComponentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CheckedComponentState(state, value)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "state", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### tutorial.doc_loader.sub_parsers._CheckedComponentState._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.sub_parsers._CheckedComponentState", 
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

### tutorial.doc_loader.sub_parsers._CheckedComponentState._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CheckedComponentState object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.sub_parsers._CheckedComponentState", 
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

### tutorial.doc_loader.sub_parsers._CheckedComponentState._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CheckedComponentState object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.sub_parsers._CheckedComponentState", 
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

### tutorial.doc_loader.sub_parsers._CheckedComponentState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.sub_parsers._CheckedComponentState"
}

### tutorial.doc_loader.sub_parsers._CheckedComponentState.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.sub_parsers._CheckedComponentState"
}

### tutorial.doc_loader.sub_parsers._EFFECT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "ACTIVATE", 
    "CLEAR_SCENE", 
    "CLOSE_HINT", 
    "CLOSE_VIEW", 
    "DEACTIVATE", 
    "EFFECTS_GROUP", 
    "FINISH_TRAINING", 
    "GLOBAL_ACTIVATE", 
    "GLOBAL_DEACTIVATE", 
    "GO_SCENE", 
    "INVOKE_GUI_CMD", 
    "LOAD_VIEW", 
    "PLAY_ANIMATION", 
    "PLAY_SOUND", 
    "REFUSE_TRAINING", 
    "REMOVE_ACTION", 
    "RUN_TRIGGER", 
    "SELECT_VEHICLE_IN_HANGAR", 
    "SET_ACTION", 
    "SET_ALLOWED_TO_FIGHT", 
    "SET_GUI_ITEM_CRITERIA", 
    "SET_GUI_ITEM_VIEW_CRITERIA", 
    "SET_ITEM_PROPS", 
    "SET_VAR", 
    "SHOW_DIALOG", 
    "SHOW_HINT", 
    "SHOW_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.doc_loader.sub_parsers._Padding

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_Padding(left, top, right, bottom)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bottom", 
    "left", 
    "right", 
    "top"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### tutorial.doc_loader.sub_parsers._Padding._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.sub_parsers._Padding", 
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

### tutorial.doc_loader.sub_parsers._Padding._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _Padding object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.sub_parsers._Padding", 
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

### tutorial.doc_loader.sub_parsers._Padding._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _Padding object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.sub_parsers._Padding", 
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

### tutorial.doc_loader.sub_parsers._Padding.bottom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.sub_parsers._Padding"
}

### tutorial.doc_loader.sub_parsers._Padding.left

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.sub_parsers._Padding"
}

### tutorial.doc_loader.sub_parsers._Padding.right

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.sub_parsers._Padding"
}

### tutorial.doc_loader.sub_parsers._Padding.top

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.sub_parsers._Padding"
}

### tutorial.doc_loader.sub_parsers._conditions

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "tags", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "tutorial.doc_loader.sub_parsers.ConditionTags"
}

### tutorial.doc_loader.sub_parsers._getClass

- Kind: function
- Signature: (entityID, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "entityID", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._parseConditions

- Kind: function
- Signature: (xmlCtx, section, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._parseDialog

- Kind: function
- Signature: (xmlCtx, section, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 1015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._parseEffect

- Kind: function
- Signature: (xmlCtx, section, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._parseEffectTriggeredCondition

- Kind: function
- Signature: (xmlCtx, section, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._parseGuiItem

- Kind: function
- Signature: (xmlCtx, section, flags, itemFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags", 
      "itemFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 838, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._parseMessage

- Kind: function
- Signature: (xmlCtx, section, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._parseNeededState

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._parseOneState

- Kind: function
- Signature: (xml, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xml", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._parseWindow

- Kind: function
- Signature: (xmlCtx, section, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readAction

- Kind: function
- Signature: (xmlCtx, section, eventType, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "eventType", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 1131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readActivateEffectSection

- Kind: function
- Signature: (xmlCtx, section, flags, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags", 
      "conditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readAsBoosterSection

- Kind: function
- Signature: (_, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "_", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readAsDictSection

- Kind: function
- Signature: (_, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "_", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readAsEquipmentSection

- Kind: function
- Signature: (_, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "_", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readAsIntSequence

- Kind: function
- Signature: (_, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "_", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readAsItemSection

- Kind: function
- Signature: (_, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "_", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 922, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readAsItemsDict

- Kind: function
- Signature: (_, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "_", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readAsListSection

- Kind: function
- Signature: (_, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "_", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readAsStringSection

- Kind: function
- Signature: (name, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readAsVehItemNameSection

- Kind: function
- Signature: (itemName, itemIDsMethod, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "itemName", 
      "itemIDsMethod", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 901, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readAsVehTypeNameSection

- Kind: function
- Signature: (_, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "_", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readClassCondition

- Kind: function
- Signature: (xmlCtx, section, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readClickAction

- Kind: function
- Signature: (xmlCtx, section, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 1153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readClickOutsideAction

- Kind: function
- Signature: (xmlCtx, section, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 1157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readCloseHintSection

- Kind: function
- Signature: (xmlCtx, section, _, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_", 
      "conditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readCloseViewEffectSection

- Kind: function
- Signature: (xmlCtx, section, flags, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags", 
      "conditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readComplexCondition

- Kind: function
- Signature: (xmlCtx, section, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readComplexConditionAnd

- Kind: function
- Signature: (xmlCtx, section, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readComplexConditionOr

- Kind: function
- Signature: (xmlCtx, section, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readComponentOnSceneCondition

- Kind: function
- Signature: (xmlCtx, section, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readConnectedItemCondition

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readCurrentSceneCondition

- Kind: function
- Signature: (xmlCtx, section, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readDeactivateEffectSection

- Kind: function
- Signature: (xmlCtx, section, flags, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags", 
      "conditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readDisableAction

- Kind: function
- Signature: (xmlCtx, section, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 1169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readEffectNotTriggeredCondition

- Kind: function
- Signature: (xmlCtx, section, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readEffectTriggeredCondition

- Kind: function
- Signature: (xmlCtx, section, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readEffectsGroupSection

- Kind: function
- Signature: (xmlCtx, section, flags, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags", 
      "conditions"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readEnableAction

- Kind: function
- Signature: (xmlCtx, section, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 1165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readEscapeAction

- Kind: function
- Signature: (xmlCtx, section, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 1161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readFlagCondition

- Kind: function
- Signature: (xmlCtx, section, state, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "state", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readGameAttribute

- Kind: function
- Signature: (xmlCtx, section, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 1173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readGameItemCondition

- Kind: function
- Signature: (xmlCtx, section, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readGlobalActivateEffectSection

- Kind: function
- Signature: (xmlCtx, section, _, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_", 
      "conditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readGlobalDeactivateEffectSection

- Kind: function
- Signature: (xmlCtx, section, _, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_", 
      "conditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readGlobalFlagCondition

- Kind: function
- Signature: (xmlCtx, section, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readGoSceneSection

- Kind: function
- Signature: (xmlCtx, section, _, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_", 
      "conditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readGuiItemCriteria

- Kind: function
- Signature: (xmlCtx, section, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 1101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readGuiItemPropertiesEffectSection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_", 
      "conditions", 
      "fixedProp"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 627, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readGuiItemViewCriteria

- Kind: function
- Signature: (xmlCtx, section, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 1117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readInvokeGuiCmdSection

- Kind: function
- Signature: (xmlCtx, section, _, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_", 
      "conditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readPlayAnimationEffectSection

- Kind: function
- Signature: (xmlCtx, section, _, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_", 
      "conditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readPlaySoundEffectSection

- Kind: function
- Signature: (xmlCtx, section, flags, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags", 
      "conditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readRemoveActionSection

- Kind: function
- Signature: (xmlCtx, section, _, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_", 
      "conditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readRunTriggerEffectSection

- Kind: function
- Signature: (xmlCtx, section, _, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_", 
      "conditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readSelectVehicleInHangarSection

- Kind: function
- Signature: (xmlCtx, section, flags, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags", 
      "conditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readServiceCondition

- Kind: function
- Signature: (xmlCtx, section, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readSetActionSection

- Kind: function
- Signature: (xmlCtx, section, _, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_", 
      "conditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readSetAllowedToFightEffectSection

- Kind: function
- Signature: (xmlCtx, section, _, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_", 
      "conditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readSetGuiItemCriteria

- Kind: function
- Signature: (xmlCtx, section, _, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_", 
      "conditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readSetVarSection

- Kind: function
- Signature: (xmlCtx, section, _, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_", 
      "conditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readShowDialogSection

- Kind: function
- Signature: (xmlCtx, section, _, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_", 
      "conditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readShowHintSection

- Kind: function
- Signature: (xmlCtx, section, _, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_", 
      "conditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readShowWindowSection

- Kind: function
- Signature: (xmlCtx, section, _, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_", 
      "conditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readVarCondition

- Kind: function
- Signature: (xmlCtx, section, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readViewPresentCondition

- Kind: function
- Signature: (xmlCtx, section, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._readWindowOnSceneCondition

- Kind: function
- Signature: (xmlCtx, section, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers._setReadGuiItemViewCriteria

- Kind: function
- Signature: (xmlCtx, section, _, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "_", 
      "conditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers.makeSimpleEffectReader

- Kind: function
- Signature: (effectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "effectType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers.namedtuple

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

### tutorial.doc_loader.sub_parsers.parseAction

- Kind: function
- Signature: (xmlCtx, section, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers.parseActions

- Kind: function
- Signature: (xmlCtx, section, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers.parseBonus

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers.parseEntity

- Kind: function
- Signature: (xmlCtx, name, section, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "name", 
      "section", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 1227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers.parseHint

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 1257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers.parseID

- Kind: function
- Signature: (xmlCtx, section, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers.parseTrigger

- Kind: function
- Signature: (xmlCtx, section, flags, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags", 
      "chapter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers.parseVarSet

- Kind: function
- Signature: (xmlCtx, section, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 971, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.doc_loader.sub_parsers.readConditions

- Kind: function
- Signature: (xmlCtx, section, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers.readValidateVarTriggerSection

- Kind: function
- Signature: (xmlCtx, section, triggerID, clazz, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "triggerID", 
      "clazz"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### tutorial.doc_loader.sub_parsers.readValues

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 1239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers.readVarValue

- Kind: function
- Signature: (name, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 962, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers.setConditionsParsers

- Kind: function
- Signature: (parsers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "parsers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers.setDialogsParsers

- Kind: function
- Signature: (parsers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "parsers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 1008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers.setEffectsParsers

- Kind: function
- Signature: (parsers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "parsers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers.setEntitiesParsers

- Kind: function
- Signature: (parsers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "parsers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 1219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers.setTriggersParsers

- Kind: function
- Signature: (parsers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "parsers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 795, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers.setWindowsParsers

- Kind: function
- Signature: (parsers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "parsers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/sub_parsers/__init__.py", 
    "first_line": 1056, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.sub_parsers.translation

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/html/__init__.py", 
    "first_line": 32, 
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

- tutorial.doc_loader.sub_parsers.ConditionTags — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.sub_parsers.GuiEventType — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.sub_parsers.LAYER_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.sub_parsers.SOUND_EVENT — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.sub_parsers._ArrowProps — DECLARES_METHOD → tutorial.doc_loader.sub_parsers._ArrowProps._asdict (Runtime class dictionary)
- tutorial.doc_loader.sub_parsers._ArrowProps — DECLARES_METHOD → tutorial.doc_loader.sub_parsers._ArrowProps._make (Runtime class dictionary)
- tutorial.doc_loader.sub_parsers._ArrowProps — DECLARES_METHOD → tutorial.doc_loader.sub_parsers._ArrowProps._replace (Runtime class dictionary)
- tutorial.doc_loader.sub_parsers._ArrowProps — DECLARES_PROPERTY → tutorial.doc_loader.sub_parsers._ArrowProps.direction (Runtime property descriptor)
- tutorial.doc_loader.sub_parsers._ArrowProps — DECLARES_PROPERTY → tutorial.doc_loader.sub_parsers._ArrowProps.loop (Runtime property descriptor)
- tutorial.doc_loader.sub_parsers._ArrowProps — DECLARES_PROPERTY → tutorial.doc_loader.sub_parsers._ArrowProps.positionValue (Runtime property descriptor)
- tutorial.doc_loader.sub_parsers._ArrowProps — DECLARES_PROPERTY → tutorial.doc_loader.sub_parsers._ArrowProps.textPadding (Runtime property descriptor)
- tutorial.doc_loader.sub_parsers._ArrowProps — INHERITS → __builtin__.tuple (Runtime class __bases__)
- tutorial.doc_loader.sub_parsers._COND_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.sub_parsers._CheckedComponentState — DECLARES_METHOD → tutorial.doc_loader.sub_parsers._CheckedComponentState._asdict (Runtime class dictionary)
- tutorial.doc_loader.sub_parsers._CheckedComponentState — DECLARES_METHOD → tutorial.doc_loader.sub_parsers._CheckedComponentState._make (Runtime class dictionary)
- tutorial.doc_loader.sub_parsers._CheckedComponentState — DECLARES_METHOD → tutorial.doc_loader.sub_parsers._CheckedComponentState._replace (Runtime class dictionary)
- tutorial.doc_loader.sub_parsers._CheckedComponentState — DECLARES_PROPERTY → tutorial.doc_loader.sub_parsers._CheckedComponentState.state (Runtime property descriptor)
- tutorial.doc_loader.sub_parsers._CheckedComponentState — DECLARES_PROPERTY → tutorial.doc_loader.sub_parsers._CheckedComponentState.value (Runtime property descriptor)
- tutorial.doc_loader.sub_parsers._CheckedComponentState — INHERITS → __builtin__.tuple (Runtime class __bases__)
- tutorial.doc_loader.sub_parsers._EFFECT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.sub_parsers._Padding — DECLARES_METHOD → tutorial.doc_loader.sub_parsers._Padding._asdict (Runtime class dictionary)
- tutorial.doc_loader.sub_parsers._Padding — DECLARES_METHOD → tutorial.doc_loader.sub_parsers._Padding._make (Runtime class dictionary)
- tutorial.doc_loader.sub_parsers._Padding — DECLARES_METHOD → tutorial.doc_loader.sub_parsers._Padding._replace (Runtime class dictionary)
- tutorial.doc_loader.sub_parsers._Padding — DECLARES_PROPERTY → tutorial.doc_loader.sub_parsers._Padding.bottom (Runtime property descriptor)
- tutorial.doc_loader.sub_parsers._Padding — DECLARES_PROPERTY → tutorial.doc_loader.sub_parsers._Padding.left (Runtime property descriptor)
- tutorial.doc_loader.sub_parsers._Padding — DECLARES_PROPERTY → tutorial.doc_loader.sub_parsers._Padding.right (Runtime property descriptor)
- tutorial.doc_loader.sub_parsers._Padding — DECLARES_PROPERTY → tutorial.doc_loader.sub_parsers._Padding.top (Runtime property descriptor)
- tutorial.doc_loader.sub_parsers._Padding — INHERITS → __builtin__.tuple (Runtime class __bases__)
- tutorial.doc_loader.sub_parsers.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.sub_parsers — EXPOSES_RUNTIME_INSTANCE → tutorial.doc_loader.sub_parsers.ConditionTags (Instance found in module global namespace)
- tutorial.doc_loader.sub_parsers — IMPORTS → importlib (Runtime module namespace reference)
- tutorial.doc_loader.sub_parsers — IMPORTS → items._xml (Runtime module namespace reference)
- tutorial.doc_loader.sub_parsers — IMPORTS → items.vehicles (Runtime module namespace reference)
- tutorial.doc_loader.sub_parsers — IMPORTS → nations (Runtime module namespace reference)
- tutorial.doc_loader.sub_parsers — IMPORTS → resource_helper (Runtime module namespace reference)
- tutorial.doc_loader.sub_parsers — IMPORTS → tutorial.data.chapter (Runtime module namespace reference)
- tutorial.doc_loader.sub_parsers — IMPORTS → tutorial.data.conditions (Runtime module namespace reference)
- tutorial.doc_loader.sub_parsers — IMPORTS → tutorial.data.effects (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:46Z | runtime_introspection | Read-only REPL inventory: 121 symbols and 38 relationships.
