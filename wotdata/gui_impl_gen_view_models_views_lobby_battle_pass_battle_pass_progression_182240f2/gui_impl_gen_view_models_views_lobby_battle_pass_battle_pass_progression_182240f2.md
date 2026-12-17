# gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model runtime API

- Module: gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:11:46Z
- Symbols: 231
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ActionTypes", 
    "Array", 
    "AwardsWidgetModel", 
    "BattlePassProgressionsViewModel", 
    "BattlePassWidget3DStyleViewModel", 
    "BattlePassWidgetFinalRewardsViewModel", 
    "ChapterStates", 
    "ChapterType", 
    "CharacterWidgetViewModel", 
    "CommonViewModel", 
    "Enum", 
    "RewardItemModel", 
    "RewardLevelModel", 
    "UserListModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.ActionTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVATECHAPTER", 
    "BUY", 
    "BUYLEVEL", 
    "NOACTION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array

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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.addArray

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.addBool

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.addMap

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.addNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.addReal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.addResource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.addString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.addViewModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.getValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.remove

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.removeValues

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.reserve

- Kind: method
- Signature: (self, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_initialize", 
    "collectionEntryPoint", 
    "getBpcoinCount", 
    "getCollectionEntryPointType", 
    "getIsBpCoinEnabled", 
    "getIsChooseRewardsEnabled", 
    "getIsTalerEnabled", 
    "getIsTicketsEnabled", 
    "getNotChosenRewardCount", 
    "getTalerCount", 
    "getTankmenScreenID", 
    "getTicketsCount", 
    "onBpcoinClick", 
    "onTakeRewardsClick", 
    "setBpcoinCount", 
    "setIsBpCoinEnabled", 
    "setIsChooseRewardsEnabled", 
    "setIsTalerEnabled", 
    "setIsTicketsEnabled", 
    "setNotChosenRewardCount", 
    "setTalerCount", 
    "setTankmenScreenID", 
    "setTicketsCount", 
    "showTalers", 
    "showTankmen", 
    "showTickets"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/awards_widget_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.collectionEntryPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel"
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.getBpcoinCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/awards_widget_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.getCollectionEntryPointType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/awards_widget_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.getIsBpCoinEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/awards_widget_model.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.getIsChooseRewardsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/awards_widget_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.getIsTalerEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/awards_widget_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.getIsTicketsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/awards_widget_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/awards_widget_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.getTalerCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/awards_widget_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.getTankmenScreenID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/awards_widget_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.getTicketsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/awards_widget_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.setBpcoinCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/awards_widget_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.setIsBpCoinEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/awards_widget_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.setIsChooseRewardsEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/awards_widget_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.setIsTalerEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/awards_widget_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.setIsTicketsEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/awards_widget_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.setNotChosenRewardCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/awards_widget_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.setTalerCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/awards_widget_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.setTankmenScreenID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/awards_widget_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.setTicketsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/awards_widget_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 89, 
  "attribute_names": [
    "_initialize", 
    "awardsWidget", 
    "chapterCharacter", 
    "getActionType", 
    "getAwardsWidgetType", 
    "getChapterCharacterType", 
    "getChapterID", 
    "getChapterState", 
    "getChapterType", 
    "getCurrentPointsInChapter", 
    "getCurrentPointsInLevel", 
    "getExpireTime", 
    "getFreeFinalRewards", 
    "getFreeFinalRewardsType", 
    "getFreePointsInChapter", 
    "getFreePointsInLevel", 
    "getHasExtra", 
    "getIsChooseDeviceEnabled", 
    "getIsPaused", 
    "getIsSeasonEndingSoon", 
    "getIsStarterPack", 
    "getIsStyleTaken", 
    "getIsWalletAvailable", 
    "getLevelsType", 
    "getPaidFinalRewards", 
    "getPaidFinalRewardsType", 
    "getPotentialLevel", 
    "getPreviousFreePointsInChapter", 
    "getPreviousFreePointsInLevel", 
    "getPreviousLevel", 
    "getPreviousPointsInChapter", 
    "getPreviousPointsInLevel", 
    "getPreviousPotentialLevel", 
    "getSeasonNum", 
    "getShowBuyAnimations", 
    "getShowLevelsAnimations", 
    "getShowReplaceRewardsAnimations", 
    "getStarterPackRewardsType", 
    "getTankmenScreenID", 
    "getTimeLeft", 
    "getWidget3dStyleType", 
    "getWidgetFinalRewardsType", 
    "levels", 
    "onAboutClick", 
    "onChapterActivate", 
    "onChapterChoice", 
    "onClose", 
    "onFinishedAnimation", 
    "onLevelsAnimationFinished", 
    "onOpenShopClick", 
    "onPointsInfoClick", 
    "onStyleBonusPreview", 
    "onTakeAllClick", 
    "onTakeClick", 
    "onViewLoaded", 
    "setActionType", 
    "setChapterID", 
    "setChapterState", 
    "setChapterType", 
    "setCurrentPointsInChapter", 
    "setCurrentPointsInLevel", 
    "setExpireTime", 
    "setFreeFinalRewards", 
    "setFreePointsInChapter", 
    "setFreePointsInLevel", 
    "setHasExtra", 
    "setIsChooseDeviceEnabled", 
    "setIsPaused", 
    "setIsSeasonEndingSoon", 
    "setIsStarterPack", 
    "setIsStyleTaken", 
    "setIsWalletAvailable", 
    "setPaidFinalRewards", 
    "setPotentialLevel", 
    "setPreviousFreePointsInChapter", 
    "setPreviousFreePointsInLevel", 
    "setPreviousLevel", 
    "setPreviousPointsInChapter", 
    "setPreviousPointsInLevel", 
    "setPreviousPotentialLevel", 
    "setSeasonNum", 
    "setShowBuyAnimations", 
    "setShowLevelsAnimations", 
    "setShowReplaceRewardsAnimations", 
    "setTankmenScreenID", 
    "setTimeLeft", 
    "starterPackRewards", 
    "widget3dStyle", 
    "widgetFinalRewards"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_pass.common_view_model.CommonViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.awardsWidget

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel"
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.chapterCharacter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel"
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getActionType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getAwardsWidgetType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getChapterCharacterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getChapterState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getChapterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getCurrentPointsInChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getCurrentPointsInLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getExpireTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getFreeFinalRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getFreeFinalRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getFreePointsInChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getFreePointsInLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getHasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getIsChooseDeviceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getIsPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getIsSeasonEndingSoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getIsStarterPack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getIsStyleTaken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getIsWalletAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getLevelsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getPaidFinalRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getPaidFinalRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getPotentialLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getPreviousFreePointsInChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getPreviousFreePointsInLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getPreviousLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getPreviousPointsInChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getPreviousPointsInLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getPreviousPotentialLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getShowBuyAnimations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getShowLevelsAnimations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getShowReplaceRewardsAnimations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getStarterPackRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getTankmenScreenID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getWidget3dStyleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getWidgetFinalRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.levels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel"
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setActionType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setChapterID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setChapterState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setChapterType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setCurrentPointsInChapter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setCurrentPointsInLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setExpireTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setFreeFinalRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setFreePointsInChapter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setFreePointsInLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setHasExtra

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setIsChooseDeviceEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setIsPaused

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setIsSeasonEndingSoon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setIsStarterPack

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setIsStyleTaken

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setIsWalletAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setPaidFinalRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setPotentialLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setPreviousFreePointsInChapter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setPreviousFreePointsInLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setPreviousLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setPreviousPointsInChapter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setPreviousPointsInLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setPreviousPotentialLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setSeasonNum

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setShowBuyAnimations

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setShowLevelsAnimations

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setShowReplaceRewardsAnimations

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setTankmenScreenID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setTimeLeft

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_progressions_view_model.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.starterPackRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel"
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.widget3dStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel"
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.widgetFinalRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel"
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getStyleId", 
    "getStyleName", 
    "getVehicleInfoType", 
    "onPreviewClick", 
    "setStyleId", 
    "setStyleName", 
    "vehicleInfo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_widget_3d_style_view_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel.getStyleId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_widget_3d_style_view_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel.getStyleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_widget_3d_style_view_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel.getVehicleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_widget_3d_style_view_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel.setStyleId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_widget_3d_style_view_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel.setStyleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_widget_3d_style_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel.vehicleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel"
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "attachmentsSetInfo", 
    "getAttachmentsSetInfoType", 
    "getBattleQuest", 
    "getStyleInfoType", 
    "getTankmanInfoType", 
    "getVehicleInfoType", 
    "onRewardPreviewClick", 
    "setBattleQuest", 
    "showTankmen", 
    "styleInfo", 
    "tankmanInfo", 
    "vehicleInfo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_widget_final_rewards_view_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel.attachmentsSetInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel"
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel.getAttachmentsSetInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_widget_final_rewards_view_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel.getBattleQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_widget_final_rewards_view_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel.getStyleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_widget_final_rewards_view_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel.getTankmanInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_widget_final_rewards_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel.getVehicleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_widget_final_rewards_view_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel.setBattleQuest

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_widget_final_rewards_view_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel.styleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel"
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel.tankmanInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel"
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel.vehicleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel"
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.ChapterStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "COMPLETED", 
    "NOTSTARTED", 
    "PAUSED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.ChapterType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMMON", 
    "EXTRA", 
    "HOLIDAY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CharacterWidgetViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "free", 
    "getFreeType", 
    "getPaidType", 
    "paid"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CharacterWidgetViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CharacterWidgetViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/character_widget_view_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CharacterWidgetViewModel.free

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CharacterWidgetViewModel"
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CharacterWidgetViewModel.getFreeType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CharacterWidgetViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/character_widget_view_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CharacterWidgetViewModel.getPaidType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CharacterWidgetViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/character_widget_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CharacterWidgetViewModel.paid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CharacterWidgetViewModel"
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getCanBuy", 
    "getCurrentLevel", 
    "getIsBattlePassPurchased", 
    "getTitle", 
    "onClosed", 
    "setCanBuy", 
    "setCurrentLevel", 
    "setIsBattlePassPurchased", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/common_view_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel.getCanBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/common_view_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/common_view_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel.getIsBattlePassPurchased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/common_view_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/common_view_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel.setCanBuy

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/common_view_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel.setCurrentLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/common_view_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel.setIsBattlePassPurchased

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/common_view_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/common_view_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "SIZE_ADAPTIVE", 
    "SIZE_BIG", 
    "SIZE_SMALL", 
    "_initialize", 
    "getBigIcon", 
    "getIcon", 
    "getId", 
    "getIsCollectionEntity", 
    "getItem", 
    "getItemType", 
    "getOverlayType", 
    "getType", 
    "getUserName", 
    "setBigIcon", 
    "setIcon", 
    "setId", 
    "setIsCollectionEntity", 
    "setItem", 
    "setItemType", 
    "setOverlayType", 
    "setType", 
    "setUserName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.getBigIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.getIsCollectionEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.getItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.getItemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.setBigIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.setIsCollectionEntity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.setItem

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.setItemType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.setOverlayType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "DISABLED", 
    "NOT_CHOSEN", 
    "NOT_REACHED", 
    "REACHED", 
    "_initialize", 
    "freeRewardItems", 
    "getFreeRewardItemsType", 
    "getIsFreeRewardChoiceEnabled", 
    "getIsPaidRewardChoiceEnabled", 
    "getIsRare", 
    "getLevel", 
    "getLevelPoints", 
    "getNeedTakeFree", 
    "getNeedTakePaid", 
    "getPaidRewardItemsType", 
    "getState", 
    "paidRewardItems", 
    "setIsFreeRewardChoiceEnabled", 
    "setIsPaidRewardChoiceEnabled", 
    "setIsRare", 
    "setLevel", 
    "setLevelPoints", 
    "setNeedTakeFree", 
    "setNeedTakePaid", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_level_model.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.freeRewardItems

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel"
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.getFreeRewardItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_level_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.getIsFreeRewardChoiceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_level_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.getIsPaidRewardChoiceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_level_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.getIsRare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_level_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_level_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.getLevelPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_level_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.getNeedTakeFree

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_level_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.getNeedTakePaid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_level_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.getPaidRewardItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_level_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_level_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.paidRewardItems

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel"
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.setIsFreeRewardChoiceEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_level_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.setIsPaidRewardChoiceEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_level_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.setIsRare

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_level_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_level_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.setLevelPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_level_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.setNeedTakeFree

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_level_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.setNeedTakePaid

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_level_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_level_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_UserListModel__onItemClicked", 
    "_UserListModel__onSelectionChanged", 
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "_initialize", 
    "addArray", 
    "addBool", 
    "addNumber", 
    "addReal", 
    "addSelectedIndex", 
    "addString", 
    "addViewModel", 
    "clearItems", 
    "findIndexes", 
    "findItems", 
    "getItem", 
    "getItemsLength", 
    "getSelectedItem", 
    "getSelectedItems", 
    "invalidate", 
    "onUserItemClicked", 
    "onUserSelectionChanged", 
    "removeItemByIndex", 
    "removeItemByIndexes", 
    "removeSelectedIndexes", 
    "reserve"
  ], 
  "bases": [
    "gui.impl.gen.view_models.ui_kit.list_model.ListModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel._UserListModel__onItemClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel._UserListModel__onSelectionChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.addArray

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.addBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.addNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.addReal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.addSelectedIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.addString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.addViewModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.clearItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.findIndexes

- Kind: method
- Signature: (self, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.findItems

- Kind: method
- Signature: (self, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.getItem

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.getItemsLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.getSelectedItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.getSelectedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.removeItemByIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.removeItemByIndexes

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.removeSelectedIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.reserve

- Kind: method
- Signature: (self, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "capacity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 194, 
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

- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.ActionTypes — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.addArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.addBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.addMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.addNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.addReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.addResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.addString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.addViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.clear (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.getValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.invalidate (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.remove (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.removeValues (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.reserve (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.setArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.setBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.setMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.setNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.setReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.setResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.setString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.setViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array.transaction (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Array — INHERITS → typing.Iterable (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.getBpcoinCount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.getCollectionEntryPointType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.getIsBpCoinEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.getIsChooseRewardsEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.getIsTalerEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.getIsTicketsEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.getTalerCount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.getTankmenScreenID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.getTicketsCount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.setBpcoinCount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.setIsBpCoinEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.setIsChooseRewardsEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.setIsTalerEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.setIsTicketsEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.setNotChosenRewardCount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.setTalerCount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.setTankmenScreenID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.setTicketsCount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel.collectionEntryPoint (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.AwardsWidgetModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getActionType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getAwardsWidgetType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getChapterCharacterType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getChapterID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getChapterState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getChapterType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getCurrentPointsInChapter (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getCurrentPointsInLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getExpireTime (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getFreeFinalRewards (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getFreeFinalRewardsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getFreePointsInChapter (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getFreePointsInLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getHasExtra (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getIsChooseDeviceEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getIsPaused (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getIsSeasonEndingSoon (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getIsStarterPack (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getIsStyleTaken (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getIsWalletAvailable (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getLevelsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getPaidFinalRewards (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getPaidFinalRewardsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getPotentialLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getPreviousFreePointsInChapter (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getPreviousFreePointsInLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getPreviousLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getPreviousPointsInChapter (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getPreviousPointsInLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getPreviousPotentialLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getSeasonNum (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getShowBuyAnimations (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getShowLevelsAnimations (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getShowReplaceRewardsAnimations (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getStarterPackRewardsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getTankmenScreenID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getTimeLeft (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getWidget3dStyleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.getWidgetFinalRewardsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setActionType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setChapterID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setChapterState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setChapterType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setCurrentPointsInChapter (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setCurrentPointsInLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setExpireTime (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setFreeFinalRewards (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setFreePointsInChapter (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setFreePointsInLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setHasExtra (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setIsChooseDeviceEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setIsPaused (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setIsSeasonEndingSoon (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setIsStarterPack (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setIsStyleTaken (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setIsWalletAvailable (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setPaidFinalRewards (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setPotentialLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setPreviousFreePointsInChapter (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setPreviousFreePointsInLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setPreviousLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setPreviousPointsInChapter (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setPreviousPointsInLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setPreviousPotentialLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setSeasonNum (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setShowBuyAnimations (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setShowLevelsAnimations (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setShowReplaceRewardsAnimations (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setTankmenScreenID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.setTimeLeft (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.awardsWidget (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.chapterCharacter (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.levels (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.starterPackRewards (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.widget3dStyle (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel.widgetFinalRewards (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassProgressionsViewModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_pass.common_view_model.CommonViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel.getStyleId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel.getStyleName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel.getVehicleInfoType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel.setStyleId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel.setStyleName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel.vehicleInfo (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidget3DStyleViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel.getAttachmentsSetInfoType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel.getBattleQuest (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel.getStyleInfoType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel.getTankmanInfoType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel.getVehicleInfoType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel.setBattleQuest (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel.attachmentsSetInfo (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel.styleInfo (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel.tankmanInfo (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel.vehicleInfo (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.BattlePassWidgetFinalRewardsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.ChapterStates — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.ChapterType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CharacterWidgetViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CharacterWidgetViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CharacterWidgetViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CharacterWidgetViewModel.getFreeType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CharacterWidgetViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CharacterWidgetViewModel.getPaidType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CharacterWidgetViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CharacterWidgetViewModel.free (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CharacterWidgetViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CharacterWidgetViewModel.paid (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CharacterWidgetViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel.getCanBuy (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel.getCurrentLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel.getIsBattlePassPurchased (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel.getTitle (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel.setCanBuy (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel.setCurrentLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel.setIsBattlePassPurchased (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel.setTitle (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.CommonViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Enum — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Enum._convert (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.getBigIcon (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.getIcon (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.getId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.getIsCollectionEntity (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.getItem (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.getItemType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.getOverlayType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.getType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.getUserName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.setBigIcon (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.setIcon (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.setId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.setIsCollectionEntity (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.setItem (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.setItemType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.setOverlayType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.setType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel.setUserName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardItemModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.getFreeRewardItemsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.getIsFreeRewardChoiceEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.getIsPaidRewardChoiceEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.getIsRare (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.getLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.getLevelPoints (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.getNeedTakeFree (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.getNeedTakePaid (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.getPaidRewardItemsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.getState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.setIsFreeRewardChoiceEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.setIsPaidRewardChoiceEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.setIsRare (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.setLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.setLevelPoints (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.setNeedTakeFree (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.setNeedTakePaid (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.setState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.freeRewardItems (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel.paidRewardItems (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.RewardLevelModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel._UserListModel__onItemClicked (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel._UserListModel__onSelectionChanged (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.addArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.addBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.addNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.addReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.addSelectedIndex (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.addString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.addViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.clearItems (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.findIndexes (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.findItems (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.getItem (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.getItemsLength (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.getSelectedItem (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.getSelectedItems (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.invalidate (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.removeItemByIndex (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.removeItemByIndexes (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.removeSelectedIndexes (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel.reserve (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_progressions_view_model.UserListModel — INHERITS → gui.impl.gen.view_models.ui_kit.list_model.ListModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:11:46Z | runtime_introspection | Read-only REPL inventory: 231 symbols and 230 relationships.
