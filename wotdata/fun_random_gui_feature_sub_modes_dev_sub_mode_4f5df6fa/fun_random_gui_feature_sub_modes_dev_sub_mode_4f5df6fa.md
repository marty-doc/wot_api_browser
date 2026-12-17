# fun_random.gui.feature.sub_modes.dev_sub_mode runtime API

- Module: fun_random.gui.feature.sub_modes.dev_sub_mode
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:24Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.sub_modes.dev_sub_mode

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "FunBaseSubMode", 
    "FunDevSubMode", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "typing"
  ]
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "_CONFIGURATION_PATH", 
    "_FunBaseSubMode__createConfigurationProvider", 
    "_FunBaseSubMode__getAllowedVehiclesCriteria", 
    "_FunBaseSubMode__getSuitableVehiclesCriteria", 
    "_FunBaseSubMode__itemsCache", 
    "_PERIOD_INFO_CLASS", 
    "_addSubModeDefaultAccountSettings", 
    "_createSeason", 
    "_em", 
    "_modifiersDataProvider", 
    "_performanceAlertInfo", 
    "_settings", 
    "_subModeStatusTick", 
    "_subModeStatusUpdate", 
    "_updateSettings", 
    "destroy", 
    "getAssetsPointer", 
    "getCarouselBaseCriteria", 
    "getConfigurationModel", 
    "getEventEndTimestamp", 
    "getIconsResRoot", 
    "getLocalsResRoot", 
    "getModeSettings", 
    "getModifiersDataProvider", 
    "getPerformanceAlertGroup", 
    "getPriority", 
    "getSettings", 
    "getSubModeID", 
    "getSubModeImpl", 
    "getSuitableVehicles", 
    "getTimer", 
    "hasSuitableVehicles", 
    "init", 
    "isAvailable", 
    "isBattlesPossible", 
    "isEnabled", 
    "isEntryPointAvailable", 
    "isLastActiveCycleEnded", 
    "isSquadAvailable", 
    "isSuitableVehicle", 
    "isSuitableVehicleAvailable", 
    "resolveVehicleViewState", 
    "updateSettings"
  ], 
  "bases": [
    "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode", 
    "gui.game_control.season_provider.SeasonProvider"
  ]
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._FunBaseSubMode__createConfigurationProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._FunBaseSubMode__getAllowedVehiclesCriteria

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._FunBaseSubMode__getSuitableVehiclesCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._addSubModeDefaultAccountSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._createSeason

- Kind: method
- Signature: (self, cycleInfo, seasonData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cycleInfo", 
      "seasonData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._subModeStatusTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._subModeStatusUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._updateSettings

- Kind: method
- Signature: (self, subModeSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subModeSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getAssetsPointer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getCarouselBaseCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getIconsResRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getLocalsResRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getModifiersDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getPerformanceAlertGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getSubModeImpl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isBattlesPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isEntryPointAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isLastActiveCycleEnded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isSquadAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isSuitableVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "isSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isSuitableVehicleAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.resolveVehicleViewState

- Kind: method
- Signature: (self, viewState, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewState", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.updateSettings

- Kind: method
- Signature: (self, subModeSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subModeSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_subModeStatusTick", 
    "_subModeStatusUpdate", 
    "_updateSettings", 
    "clearNotification", 
    "destroy", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
  ]
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode._subModeStatusTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/dev_sub_mode.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode._subModeStatusUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/dev_sub_mode.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode._updateSettings

- Kind: method
- Signature: (self, subModeSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subModeSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/dev_sub_mode.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/dev_sub_mode.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/dev_sub_mode.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/dev_sub_mode.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/dev_sub_mode.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.dev_sub_mode._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._FunBaseSubMode__createConfigurationProvider (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._FunBaseSubMode__getAllowedVehiclesCriteria (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._FunBaseSubMode__getSuitableVehiclesCriteria (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._addSubModeDefaultAccountSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._createSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._subModeStatusTick (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._subModeStatusUpdate (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.destroy (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getAssetsPointer (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getCarouselBaseCriteria (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getEventEndTimestamp (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getIconsResRoot (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getLocalsResRoot (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getModeSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getModifiersDataProvider (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getPerformanceAlertGroup (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getPriority (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getSubModeImpl (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getSuitableVehicles (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getTimer (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.hasSuitableVehicles (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.init (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isBattlesPossible (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isEntryPointAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isLastActiveCycleEnded (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isSquadAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isSuitableVehicle (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isSuitableVehicleAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.resolveVehicleViewState (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — INHERITS → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode — INHERITS → gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode._subModeStatusTick (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode._subModeStatusUpdate (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode._updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode.clearNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode.destroy (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode.startNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode.stopNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode — INHERITS → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.dev_sub_mode — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- fun_random.gui.feature.sub_modes.dev_sub_mode — IMPORTS → logging (Runtime module namespace reference)
- fun_random.gui.feature.sub_modes.dev_sub_mode — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:24Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 49 relationships.
