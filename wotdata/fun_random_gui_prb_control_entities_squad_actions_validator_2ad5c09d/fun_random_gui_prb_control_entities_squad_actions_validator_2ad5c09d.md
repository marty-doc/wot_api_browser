# fun_random.gui.prb_control.entities.squad.actions_validator runtime API

- Module: fun_random.gui.prb_control.entities.squad.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:08Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### fun_random.gui.prb_control.entities.squad.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BATTLE_MODE_VEH_TAGS_EXCEPT_FUN", 
    "BalancedSquadSlotsValidator", 
    "BalancedSquadVehiclesValidator", 
    "FunRandomActionsValidator", 
    "FunSubModesWatcher", 
    "SquadActionsValidator", 
    "SquadPrimeTimeValidator", 
    "SquadRestrictionsVehiclesValidator", 
    "SquadVehiclesValidator", 
    "_FunRandomSquadStateValidator", 
    "_FunRandomSquadVehicleValidator", 
    "absolute_import", 
    "hasDesiredSubMode"
  ]
}

### fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_validate", 
    "addValidator", 
    "addWarning", 
    "removeValidator", 
    "removeWarning"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "validator"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "warning"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "validator"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "warning"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadSlotsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.CommanderValidator"
  ]
}

### fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadSlotsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadSlotsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/actions_validator.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadVehiclesValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadVehiclesValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadVehiclesValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/actions_validator.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createSlotsValidator", 
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
  ]
}

### fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "subModesIDs", 
      "isOrdered"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModesIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "subModesWatcher", 
      "subModeID"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createLevelsValidator", 
    "_createSlotsValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
  ]
}

### fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createLevelsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_validator.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_validator.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_validator.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getController", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator"
  ]
}

### fun_random.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator._getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/actions_validator.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/actions_validator.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.SquadRestrictionsVehiclesValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### fun_random.gui.prb_control.entities.squad.actions_validator.SquadRestrictionsVehiclesValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.SquadRestrictionsVehiclesValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/actions_validator.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getVehiclesInfo"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator"
  ]
}

### fun_random.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_validator.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadStateValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getController"
  ], 
  "bases": [
    "gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadStateValidator._getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadStateValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadVehicleValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_isVehicleSuitableForMode"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadVehicleValidator._isVehicleSuitableForMode

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadVehicleValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.prb_control.entities.squad.actions_validator.hasDesiredSubMode

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 66, 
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

- fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadSlotsValidator — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadSlotsValidator._validate (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadSlotsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadVehiclesValidator — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadVehiclesValidator._validate (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadVehiclesValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator._createSlotsValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator._createStateValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator._createVehiclesValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator — INHERITS → gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createLevelsValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator._getController (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator._validate (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator.SquadRestrictionsVehiclesValidator — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.SquadRestrictionsVehiclesValidator._validate (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.SquadRestrictionsVehiclesValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadStateValidator — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadStateValidator._getController (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadStateValidator — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadStateValidator — INHERITS → gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadVehicleValidator — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadVehicleValidator._isVehicleSuitableForMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadVehicleValidator — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadVehicleValidator — INHERITS → gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:08Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 47 relationships.
