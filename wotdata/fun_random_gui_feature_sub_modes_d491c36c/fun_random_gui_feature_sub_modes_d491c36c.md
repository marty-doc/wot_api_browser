# fun_random.gui.feature.sub_modes runtime API

- Module: fun_random.gui.feature.sub_modes
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:23Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.sub_modes

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "FunBaseSubMode", 
    "FunDevSubMode", 
    "FunSubModeImpl", 
    "absolute_import", 
    "base_sub_mode", 
    "collectFunRandomSubMode", 
    "createFunSubMode", 
    "dev_sub_mode", 
    "registerFunRandomSubMode", 
    "registerFunRandomSubModes", 
    "typing"
  ]
}

### fun_random.gui.feature.sub_modes.FunBaseSubMode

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

### fun_random.gui.feature.sub_modes.FunBaseSubMode._FunBaseSubMode__createConfigurationProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode._FunBaseSubMode__getAllowedVehiclesCriteria

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode._FunBaseSubMode__getSuitableVehiclesCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode._addSubModeDefaultAccountSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode._createSeason

- Kind: method
- Signature: (self, cycleInfo, seasonData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode._subModeStatusTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode._subModeStatusUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode._updateSettings

- Kind: method
- Signature: (self, subModeSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getAssetsPointer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getCarouselBaseCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getIconsResRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getLocalsResRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getModifiersDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getPerformanceAlertGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getSubModeImpl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.isAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.isBattlesPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.isEntryPointAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.isLastActiveCycleEnded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.isSquadAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.isSuitableVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.isSuitableVehicleAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.resolveVehicleViewState

- Kind: method
- Signature: (self, viewState, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunBaseSubMode.updateSettings

- Kind: method
- Signature: (self, subModeSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode", 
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

### fun_random.gui.feature.sub_modes.FunDevSubMode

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

### fun_random.gui.feature.sub_modes.FunDevSubMode._subModeStatusTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunDevSubMode", 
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

### fun_random.gui.feature.sub_modes.FunDevSubMode._subModeStatusUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunDevSubMode", 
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

### fun_random.gui.feature.sub_modes.FunDevSubMode._updateSettings

- Kind: method
- Signature: (self, subModeSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunDevSubMode", 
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

### fun_random.gui.feature.sub_modes.FunDevSubMode.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunDevSubMode", 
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

### fun_random.gui.feature.sub_modes.FunDevSubMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunDevSubMode", 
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

### fun_random.gui.feature.sub_modes.FunDevSubMode.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunDevSubMode", 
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

### fun_random.gui.feature.sub_modes.FunDevSubMode.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.FunDevSubMode", 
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

### fun_random.gui.feature.sub_modes.FunSubModeImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "DEV_TEST", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_modes.collectFunRandomSubMode

- Kind: function
- Signature: (subModeImpl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModeImpl"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/shared/fun_system_factory.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.createFunSubMode

- Kind: function
- Signature: (subModeSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModeSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/__init__.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.registerFunRandomSubMode

- Kind: function
- Signature: (subModeImpl, subMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "subModeImpl", 
      "subMode"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/shared/fun_system_factory.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_modes.registerFunRandomSubModes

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
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/__init__.py", 
    "first_line": 16, 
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

- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode._FunBaseSubMode__createConfigurationProvider (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode._FunBaseSubMode__getAllowedVehiclesCriteria (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode._FunBaseSubMode__getSuitableVehiclesCriteria (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode._addSubModeDefaultAccountSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode._createSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode._subModeStatusTick (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode._subModeStatusUpdate (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode._updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.destroy (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.getAssetsPointer (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.getCarouselBaseCriteria (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.getEventEndTimestamp (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.getIconsResRoot (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.getLocalsResRoot (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.getModeSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.getModifiersDataProvider (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.getPerformanceAlertGroup (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.getPriority (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.getSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.getSubModeImpl (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.getSuitableVehicles (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.getTimer (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.hasSuitableVehicles (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.init (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.isAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.isBattlesPossible (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.isEntryPointAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.isLastActiveCycleEnded (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.isSquadAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.isSuitableVehicle (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.isSuitableVehicleAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.resolveVehicleViewState (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunBaseSubMode.updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — INHERITS → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.FunBaseSubMode — INHERITS → gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.FunDevSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunDevSubMode._subModeStatusTick (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunDevSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunDevSubMode._subModeStatusUpdate (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunDevSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunDevSubMode._updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunDevSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunDevSubMode.clearNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunDevSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunDevSubMode.destroy (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunDevSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunDevSubMode.startNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunDevSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.FunDevSubMode.stopNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunDevSubMode — INHERITS → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.FunSubModeImpl — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_modes — IMPORTS → fun_random.gui.feature.sub_modes.base_sub_mode (Runtime module namespace reference)
- fun_random.gui.feature.sub_modes — IMPORTS → fun_random.gui.feature.sub_modes.dev_sub_mode (Runtime module namespace reference)
- fun_random.gui.feature.sub_modes — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:23Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 50 relationships.
