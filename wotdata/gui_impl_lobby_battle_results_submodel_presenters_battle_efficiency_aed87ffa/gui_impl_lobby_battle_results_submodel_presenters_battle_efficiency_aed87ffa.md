# gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency runtime API

- Module: gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:58Z
- Symbols: 92
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "Array", 
    "BattleEfficiencySubPresenter", 
    "BattleResultsCriticalDamageTooltipView", 
    "BattleResultsStatsTooltipView", 
    "BattleResultsSubPresenter", 
    "DetailedPersonalEfficiencyItemModel", 
    "DetailedPersonalEfficiencyModel", 
    "EFFICIENCY_ITEMS_TO_PROPERTIES", 
    "R", 
    "RandomBattleResultsViewModel", 
    "getEfficiencyParametersToPropertiesMap", 
    "getEnemies", 
    "typing"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array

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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.addArray

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.addBool

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.addMap

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.addNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.addReal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.addResource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.addString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.addViewModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.getValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.remove

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.removeValues

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.reserve

- Kind: method
- Signature: (self, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattleEfficiencySubPresenter__packBaseCaptureInfo", 
    "_BattleEfficiencySubPresenter__packDetailedPersonalEfficiency", 
    "_BattleEfficiencySubPresenter__packDetailedPersonalInfo", 
    "createToolTipContent", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter._BattleEfficiencySubPresenter__packBaseCaptureInfo

- Kind: method
- Signature: (self, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/battle_efficiency.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter._BattleEfficiencySubPresenter__packDetailedPersonalEfficiency

- Kind: method
- Signature: (self, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/battle_efficiency.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter._BattleEfficiencySubPresenter__packDetailedPersonalInfo

- Kind: method
- Signature: (self, model, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "player"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/battle_efficiency.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/battle_efficiency.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/battle_efficiency.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/battle_efficiency.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattleResultsCriticalDamageTooltipView__packContent", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "arenaUniqueID"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView._BattleResultsCriticalDamageTooltipView__packContent

- Kind: method
- Signature: (view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "view"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/wrappers.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/battle_efficiency_tooltips_views.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView.arenaUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BattleResultsStatsTooltipView__packContent", 
    "_TOOLTIPS_PACKER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "arenaUniqueID"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView._BattleResultsStatsTooltipView__packContent

- Kind: method
- Signature: (view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "view"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/wrappers.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/battle_efficiency_tooltips_views.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView.arenaUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_battleResults", 
    "addSubPresenter", 
    "createContextMenu", 
    "createToolTipContent", 
    "finalize", 
    "getBattleResults", 
    "getViewModelType", 
    "initialize", 
    "packBattleResults", 
    "removeSubPacker"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.addSubPresenter

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subPacker"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.getBattleResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.removeSubPacker

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subPacker"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CRITICAL_DAMAGE", 
    "DAMAGE_ASSISTED", 
    "DAMAGE_BLOCKED_BY_ARMOR", 
    "DAMAGE_DEALT", 
    "KILLED", 
    "NO_DAMAGE_DIRECT_HITS_RECIEVEVD", 
    "PIERCINGS", 
    "RICKOCHETS_RECEIVED", 
    "SPOTTED", 
    "STUN", 
    "STUN_COUNT", 
    "_initialize", 
    "getParamType", 
    "getValue", 
    "setParamType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_item_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.getParamType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_item_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_item_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.setParamType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_item_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_item_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getDatabaseID", 
    "getPersonalEfficiencyItems", 
    "getPersonalEfficiencyItemsType", 
    "getUserName", 
    "setDatabaseID", 
    "setPersonalEfficiencyItems", 
    "setUserName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getPersonalEfficiencyItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getPersonalEfficiencyItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.setDatabaseID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.setPersonalEfficiencyItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "FINANCIAL_REPORT", 
    "OVERVIEW", 
    "PROGRESSION", 
    "TEAMS_STATISTICS", 
    "_initialize", 
    "additionalBonus", 
    "baseCaptureInfo", 
    "battleInfo", 
    "financialReport", 
    "getAchievements", 
    "getAchievementsType", 
    "getAdditionalBonusType", 
    "getBaseCaptureInfoType", 
    "getBattleInfoType", 
    "getDetailedPersonalEfficiency", 
    "getDetailedPersonalEfficiencyType", 
    "getFinancialReportType", 
    "getPathToPlugins", 
    "getPathToPluginsType", 
    "getPlayerSatisfactionType", 
    "getRouterType", 
    "getTeamStatsType", 
    "onClose", 
    "onOpenMissions", 
    "playerSatisfaction", 
    "router", 
    "setAchievements", 
    "setDetailedPersonalEfficiency", 
    "setPathToPlugins", 
    "teamStats"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.additionalBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.baseCaptureInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.battleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.financialReport

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getAchievementsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getAdditionalBonusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getBaseCaptureInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getBattleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getDetailedPersonalEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getDetailedPersonalEfficiencyType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getFinancialReportType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getPathToPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getPathToPluginsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getPlayerSatisfactionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getRouterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getTeamStatsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.playerSatisfaction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.router

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.setAchievements

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.setDetailedPersonalEfficiency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.setPathToPlugins

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.teamStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.getEfficiencyParametersToPropertiesMap

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/battle_efficiency.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.getEnemies

- Kind: function
- Signature: (reusable, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "reusable", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/common.py", 
    "first_line": 93, 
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

- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.addArray (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.addBool (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.addMap (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.addNumber (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.addReal (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.addResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.addString (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.addViewModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.getValue (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.invalidate (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.remove (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.removeValues (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.reserve (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.setArray (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.setBool (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.setMap (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.setNumber (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.setReal (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.setResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.setString (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.setViewModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array.transaction (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Array — INHERITS → typing.Iterable (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter._BattleEfficiencySubPresenter__packBaseCaptureInfo (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter._BattleEfficiencySubPresenter__packDetailedPersonalEfficiency (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter._BattleEfficiencySubPresenter__packDetailedPersonalInfo (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleEfficiencySubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView._BattleResultsCriticalDamageTooltipView__packContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView.arenaUniqueID (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView._BattleResultsStatsTooltipView__packContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView.arenaUniqueID (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.getParamType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.getValue (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.setParamType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.setValue (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getDatabaseID (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getPersonalEfficiencyItems (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getPersonalEfficiencyItemsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getUserName (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.setDatabaseID (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.setPersonalEfficiencyItems (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.setUserName (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getAchievements (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getAchievementsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getAdditionalBonusType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getBaseCaptureInfoType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getBattleInfoType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getDetailedPersonalEfficiency (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getDetailedPersonalEfficiencyType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getFinancialReportType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getPathToPlugins (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getPathToPluginsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getPlayerSatisfactionType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getRouterType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.getTeamStatsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.setAchievements (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.setDetailedPersonalEfficiency (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.setPathToPlugins (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.additionalBonus (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.baseCaptureInfo (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.battleInfo (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.financialReport (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.playerSatisfaction (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.router (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel.teamStats (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.RandomBattleResultsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:58Z | runtime_introspection | Read-only REPL inventory: 92 symbols and 90 relationships.
