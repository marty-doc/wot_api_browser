# grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point runtime API

- Module: grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:26Z
- Symbols: 100
- Resources: 0

## Runtime symbols

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "DISABLED_STATES", 
    "GrinchBannerEntryPoint", 
    "GrinchBannerEntryPointModel", 
    "IGrinchController", 
    "IGrinchProgressionController", 
    "IPerformanceAnalyzer", 
    "PERFORMANCE_MAP", 
    "PREBATTLE_ACTION_NAME", 
    "PerformanceRiskEnum", 
    "PeriodType", 
    "R", 
    "SelectorBattleTypesUtils", 
    "State", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "isGrinchBannerEntryPointAvailable", 
    "nextTick", 
    "time_utils", 
    "typing"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_GrinchBannerEntryPoint__END_NOTIFICATIONS_PERIOD_LENGTH", 
    "_GrinchBannerEntryPoint__getPeriodStateAndActualTime", 
    "_GrinchBannerEntryPoint__isSingle", 
    "_GrinchBannerEntryPoint__onOpen", 
    "_GrinchBannerEntryPoint__onStatusUpdated", 
    "_GrinchBannerEntryPoint__updateState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_grinchCtrl", 
    "_grinchProgressionCtrl", 
    "_onLoading", 
    "_performanceAnalyzer", 
    "createToolTipContent", 
    "setIsSingle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint._GrinchBannerEntryPoint__getPeriodStateAndActualTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/banner_entry_point/grinch_banner_entry_point.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint._GrinchBannerEntryPoint__onOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/banner_entry_point/grinch_banner_entry_point.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint._GrinchBannerEntryPoint__onStatusUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/banner_entry_point/grinch_banner_entry_point.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint._GrinchBannerEntryPoint__updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/banner_entry_point/grinch_banner_entry_point.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/banner_entry_point/grinch_banner_entry_point.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/banner_entry_point/grinch_banner_entry_point.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/banner_entry_point/grinch_banner_entry_point.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint.setIsSingle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/banner_entry_point/grinch_banner_entry_point.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getDate", 
    "getEndDate", 
    "getFinishedLevelsCount", 
    "getMaxProgressionStep", 
    "getNextTimeEnable", 
    "getPerformanceRisk", 
    "getShowClaimableRewards", 
    "getState", 
    "setDate", 
    "setEndDate", 
    "setFinishedLevelsCount", 
    "setMaxProgressionStep", 
    "setNextTimeEnable", 
    "setPerformanceRisk", 
    "setShowClaimableRewards", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/lobby/banner_entry_point/grinch_banner_entry_point_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.getDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/lobby/banner_entry_point/grinch_banner_entry_point_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/lobby/banner_entry_point/grinch_banner_entry_point_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.getFinishedLevelsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/lobby/banner_entry_point/grinch_banner_entry_point_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.getMaxProgressionStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/lobby/banner_entry_point/grinch_banner_entry_point_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.getNextTimeEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/lobby/banner_entry_point/grinch_banner_entry_point_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.getPerformanceRisk

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/lobby/banner_entry_point/grinch_banner_entry_point_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.getShowClaimableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/lobby/banner_entry_point/grinch_banner_entry_point_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/lobby/banner_entry_point/grinch_banner_entry_point_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.setDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/lobby/banner_entry_point/grinch_banner_entry_point_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.setEndDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/lobby/banner_entry_point/grinch_banner_entry_point_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.setFinishedLevelsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/lobby/banner_entry_point/grinch_banner_entry_point_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.setMaxProgressionStep

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/lobby/banner_entry_point/grinch_banner_entry_point_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.setNextTimeEnable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/lobby/banner_entry_point/grinch_banner_entry_point_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.setPerformanceRisk

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/lobby/banner_entry_point/grinch_banner_entry_point_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.setShowClaimableRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/lobby/banner_entry_point/grinch_banner_entry_point_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/lobby/banner_entry_point/grinch_banner_entry_point_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController.getSquadConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController.isEventPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController.prbHintManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController.selectMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "enoughForClaimReward", 
    "getChapterDates", 
    "getClaimableRewardsSeenCount", 
    "getConfig", 
    "getCurrentChapter", 
    "getCurrentSeasonChapters", 
    "getEndEventDate", 
    "getFinalStepPrice", 
    "getGrinchVehicles", 
    "getIsFirstEntry", 
    "getMaxChapterStep", 
    "getNextChapter", 
    "getPoints", 
    "getPointsSeenCount", 
    "getPreviousPointsCount", 
    "getProgressionState", 
    "getStartEventDate", 
    "getTimeTillSeasonStart", 
    "getUserProgression", 
    "isEnabled", 
    "isStepClaimed", 
    "onDataUpdated", 
    "setClaimableRewardsSeenCount", 
    "setIsFirstEntry", 
    "setPointsSeenCount", 
    "setPreviousPointsCount", 
    "token"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.enoughForClaimReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getChapterDates

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getClaimableRewardsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getCurrentChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getCurrentSeasonChapters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getEndEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getFinalStepPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getGrinchVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getIsFirstEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getMaxChapterStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getNextChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getPointsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getPreviousPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getStartEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getTimeTillSeasonStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getUserProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.isStepClaimed

- Kind: method
- Signature: (self, chapterId, stepId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterId", 
      "stepId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.setClaimableRewardsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.setIsFirstEntry

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.setPointsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.setPreviousPointsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IPerformanceAnalyzer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getPerformanceGroup"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IPerformanceAnalyzer.getPerformanceGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IPerformanceAnalyzer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupLimitMap", 
      "defaultGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "grinch/scripts/client/grinch/skeletons/performance_analyzer.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "GRINCH_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.PerformanceRiskEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGHRISK", 
    "LOWRISK", 
    "MEDIUMRISK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.PeriodType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AFTER_CYCLE", 
    "AFTER_SEASON", 
    "ALL_NOT_AVAILABLE", 
    "ALL_NOT_AVAILABLE_END", 
    "ALL_NOT_SET", 
    "AVAILABLE", 
    "BEFORE_CYCLE", 
    "BEFORE_SEASON", 
    "BETWEEN_CYCLES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "NOT_SET", 
    "STANDALONE_NOT_AVAILABLE", 
    "STANDALONE_NOT_AVAILABLE_END", 
    "STANDALONE_NOT_SET", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.State

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BATTLESFINISHED", 
    "COMPLETED", 
    "FROZEN", 
    "INPROGRESS", 
    "INTRO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl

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

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl", 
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

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl", 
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

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl", 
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

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl", 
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

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl", 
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

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl", 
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

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl", 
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

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl", 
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

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl", 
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

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl", 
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

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl", 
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

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl", 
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

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl", 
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

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl", 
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

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings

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

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings", 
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

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.isGrinchBannerEntryPointAvailable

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

### grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.nextTick

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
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

- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel._initialize (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.getDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.getEndDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.getFinishedLevelsCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.getMaxProgressionStep (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.getNextTimeEnable (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.getPerformanceRisk (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.getShowClaimableRewards (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.getState (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.setDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.setEndDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.setFinishedLevelsCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.setMaxProgressionStep (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.setNextTimeEnable (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.setPerformanceRisk (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.setShowClaimableRewards (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel.setState (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPointModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint._GrinchBannerEntryPoint__getPeriodStateAndActualTime (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint._GrinchBannerEntryPoint__onOpen (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint._GrinchBannerEntryPoint__onStatusUpdated (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint._GrinchBannerEntryPoint__updateState (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint._getEvents (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint.createToolTipContent (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint.setIsSingle (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint.viewModel (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.GrinchBannerEntryPoint — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController.token (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IGrinchProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IPerformanceAnalyzer — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IPerformanceAnalyzer.getPerformanceGroup (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.IPerformanceAnalyzer — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.PerformanceRiskEnum — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.PeriodType — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.State — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewFlags — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewFlags.getViewType (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl._finalize (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl._getPopOverLayer (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl.createContextMenu (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl.createContextMenuContent (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl.createPopOver (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl.createPopOverContent (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl.createToolTip (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl.createToolTipContent (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings.clear (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings.flags (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings.layoutID (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings.model (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings.proxy (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings.sharedLayoutID (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point — IMPORTS → gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:26Z | runtime_introspection | Read-only REPL inventory: 100 symbols and 104 relationships.
