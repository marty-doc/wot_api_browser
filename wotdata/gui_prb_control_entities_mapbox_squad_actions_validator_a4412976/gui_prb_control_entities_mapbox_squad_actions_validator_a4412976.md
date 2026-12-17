# gui.prb_control.entities.mapbox.squad.actions_validator runtime API

- Module: gui.prb_control.entities.mapbox.squad.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:27Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.mapbox.squad.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BalancedSquadVehiclesValidator", 
    "CommanderValidator", 
    "IMapboxController", 
    "MapboxSquadActionsValidator", 
    "PrimeTimeStatus", 
    "SquadActionsValidator", 
    "SquadRestrictionsVehiclesValidator", 
    "SquadVehiclesValidator", 
    "UNIT_RESTRICTION", 
    "UnitStateValidator", 
    "ValidationResult", 
    "_MapboxStateValidator", 
    "_UnitSlotsValidator", 
    "dependency"
  ]
}

### gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite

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

### gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite", 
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

### gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite.addValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite", 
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

### gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite.addWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite", 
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

### gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite.removeValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite", 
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

### gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite.removeWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite", 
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

### gui.prb_control.entities.mapbox.squad.actions_validator.BalancedSquadVehiclesValidator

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

### gui.prb_control.entities.mapbox.squad.actions_validator.BalancedSquadVehiclesValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.BalancedSquadVehiclesValidator", 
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

### gui.prb_control.entities.mapbox.squad.actions_validator.CommanderValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_isEnabled"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator"
  ]
}

### gui.prb_control.entities.mapbox.squad.actions_validator.CommanderValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.CommanderValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.addProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.addVisitedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.forceUpdateProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getPrevBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getProgressionRestartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getUnseenItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.handleSurveyCompleted

- Kind: method
- Signature: (self, surveyData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "surveyData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.isMapVisited

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.isMapboxMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.isMapboxPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.removeProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.selectMapboxBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.setPrevBattlesPlayed

- Kind: method
- Signature: (self, numBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "numBattles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.showMapboxInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.showSurvey

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.surveyManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController"
}

### gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator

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

### gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/actions_validator.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/actions_validator.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/actions_validator.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator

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

### gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator._createLevelsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator", 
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

### gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator", 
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

### gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator", 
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

### gui.prb_control.entities.mapbox.squad.actions_validator.SquadRestrictionsVehiclesValidator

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

### gui.prb_control.entities.mapbox.squad.actions_validator.SquadRestrictionsVehiclesValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.SquadRestrictionsVehiclesValidator", 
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

### gui.prb_control.entities.mapbox.squad.actions_validator.SquadVehiclesValidator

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

### gui.prb_control.entities.mapbox.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.SquadVehiclesValidator", 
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

### gui.prb_control.entities.mapbox.squad.actions_validator.UNIT_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "BAN_IS_SET", 
    "COMMANDER_VEHICLE_NOT_SELECTED", 
    "CURFEW", 
    "FORT_DISABLED", 
    "HAS_FROZEN_VEHICLES", 
    "INVALID_TOTAL_LEVEL", 
    "IS_IN_ARENA", 
    "IS_IN_IDLE", 
    "IS_IN_PRE_ARENA", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MAX_TOTAL_LEVEL", 
    "MIN_SLOTS", 
    "MIN_TOTAL_LEVEL", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "NEED_PLAYERS_SEARCH", 
    "NOT_IN_SLOT", 
    "NOT_READY_IN_SLOTS", 
    "PLAY_LIMITS_IS_ACTIVE", 
    "RANK_RESTRICTION", 
    "ROTATION_GROUP_LOCKED", 
    "UNDEFINED", 
    "UNIT_INACTIVE_PERIPHERY_BATTLE", 
    "UNIT_INACTIVE_PERIPHERY_SORTIE", 
    "UNIT_INACTIVE_PERIPHERY_UNDEF", 
    "UNIT_IS_FULL", 
    "UNIT_IS_IN_PLAYERS_MATCHING", 
    "UNIT_IS_LOCKED", 
    "UNIT_MAINTENANCE", 
    "UNIT_MIN_CLAN_MEMBERS", 
    "UNIT_NOT_FULL", 
    "UNIT_WAITINGFORDATA", 
    "UNIT_WILL_SEARCH_PLAYERS", 
    "UNIT_WRONG_DATA", 
    "UNSUITABLE_VEHICLE", 
    "VEHICLES_GROUP_IS_FULL", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CREW_NOT_FULL", 
    "VEHICLE_INVALID_LEVEL", 
    "VEHICLE_IS_IN_BATTLE", 
    "VEHICLE_LIMITS", 
    "VEHICLE_NOT_SELECTED", 
    "VEHICLE_NOT_VALID", 
    "VEHICLE_NOT_VALID_FOR_EVENT", 
    "VEHICLE_RENT_IS_OVER", 
    "VEHICLE_WRONG_MODE", 
    "XP_PENALTY_VEHICLE_LEVELS", 
    "ZERO_TOTAL_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.mapbox.squad.actions_validator.UnitStateValidator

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

### gui.prb_control.entities.mapbox.squad.actions_validator.UnitStateValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.UnitStateValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ValidationResult(isValid, restriction, ctx)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult", 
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

### gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult", 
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

### gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult", 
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

### gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult"
}

### gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult"
}

### gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult"
}

### gui.prb_control.entities.mapbox.squad.actions_validator._MapboxStateValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator"
  ]
}

### gui.prb_control.entities.mapbox.squad.actions_validator._MapboxStateValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator._MapboxStateValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/actions_validator.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.actions_validator._UnitSlotsValidator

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

### gui.prb_control.entities.mapbox.squad.actions_validator._UnitSlotsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator._UnitSlotsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/actions_validator.py", 
    "first_line": 30, 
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

- gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.BalancedSquadVehiclesValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.BalancedSquadVehiclesValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.BalancedSquadVehiclesValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.CommanderValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.CommanderValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.CommanderValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.isActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.showSurvey (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.surveyManager (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator — INHERITS → gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator._createLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.SquadRestrictionsVehiclesValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.SquadRestrictionsVehiclesValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.SquadRestrictionsVehiclesValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.SquadVehiclesValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.SquadVehiclesValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.UNIT_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.UnitStateValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.UnitStateValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.UnitStateValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator._MapboxStateValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator._MapboxStateValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator._MapboxStateValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator._UnitSlotsValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.actions_validator._UnitSlotsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator._UnitSlotsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:27Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 61 relationships.
