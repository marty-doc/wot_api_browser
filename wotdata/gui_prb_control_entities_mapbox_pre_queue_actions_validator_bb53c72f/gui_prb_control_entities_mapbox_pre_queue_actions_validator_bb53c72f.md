# gui.prb_control.entities.mapbox.pre_queue.actions_validator runtime API

- Module: gui.prb_control.entities.mapbox.pre_queue.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:23Z
- Symbols: 95
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.mapbox.pre_queue.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "CurrentVehicleActionsValidator", 
    "ILobbyContext", 
    "IMapboxController", 
    "MapboxActionsValidator", 
    "MapboxStateValidator", 
    "MapboxVehicleValidator", 
    "PREBATTLE_RESTRICTION", 
    "PRE_QUEUE_RESTRICTION", 
    "PreQueueActionsValidator", 
    "ValidationResult", 
    "dependency", 
    "g_currentVehicle"
  ]
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite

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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite.addValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite.addWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_isEnabled", 
    "_validate", 
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ignoreEnable"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.CurrentVehicleActionsValidator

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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.CurrentVehicleActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.CurrentVehicleActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController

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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.addProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.addVisitedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.forceUpdateProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getPrevBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getProgressionRestartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getUnseenItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.handleSurveyCompleted

- Kind: method
- Signature: (self, surveyData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.isMapVisited

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.isMapboxMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.isMapboxPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.removeProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.selectMapboxBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.setPrevBattlesPlayed

- Kind: method
- Signature: (self, numBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.showMapboxInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.showSurvey

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.surveyManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController"
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/pre_queue/actions_validator.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/pre_queue/actions_validator.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxStateValidator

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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxStateValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxStateValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/pre_queue/actions_validator.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxVehicleValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_validate", 
    "validateForMapbox"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.CurrentVehicleActionsValidator"
  ]
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxVehicleValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxVehicleValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/pre_queue/actions_validator.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxVehicleValidator.validateForMapbox

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxVehicleValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/pre_queue/actions_validator.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "CREW_NOT_FULL", 
    "HAS_PLAYER_IN_BATTLE", 
    "LIMIT_AMMO", 
    "LIMIT_AT_SPG", 
    "LIMIT_CLASSES", 
    "LIMIT_CLASS_LEVEL", 
    "LIMIT_COMPONENTS", 
    "LIMIT_HEAVY_TANK", 
    "LIMIT_LEVEL", 
    "LIMIT_LIGHT_TANK", 
    "LIMIT_MAX_COUNT", 
    "LIMIT_MAX_OBSERVERS", 
    "LIMIT_MEDIUM_TANK", 
    "LIMIT_MIN_COUNT", 
    "LIMIT_NATIONS", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_SHELLS", 
    "LIMIT_SPG", 
    "LIMIT_TAGS", 
    "LIMIT_TOTAL_LEVEL", 
    "LIMIT_VEHICLES", 
    "PREVIEW_VEHICLE_IS_PRESENT", 
    "SERVER_LIMITS", 
    "TEAM_IS_IN_QUEUE", 
    "TUTORIAL_NOT_FINISHED", 
    "UNDEFINED", 
    "UNIT_NOT_FULL", 
    "UNSUITABLE_VEHICLE_FOR_BATTLE_ROYALE", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CLASS_LIMITS", 
    "VEHICLE_EPIC_ONLY", 
    "VEHICLE_GROUP_IS_NOT_READY", 
    "VEHICLE_GROUP_MIN", 
    "VEHICLE_GROUP_REQUIRED", 
    "VEHICLE_IGR_RENTALS_IS_OVER", 
    "VEHICLE_INVALID_STATES", 
    "VEHICLE_IN_BATTLE", 
    "VEHICLE_IN_PREMIUM_IGR_ONLY", 
    "VEHICLE_NOT_PRESENT", 
    "VEHICLE_NOT_READY", 
    "VEHICLE_NOT_SUPPORTED", 
    "VEHICLE_RENTALS_IS_OVER", 
    "VEHICLE_ROAMING", 
    "VEHICLE_ROTATION_GROUP_LOCKED", 
    "VEHICLE_TELECOM_RENTALS_IS_OVER", 
    "VEHICLE_WILL_BE_UNLOCKED", 
    "VEHICLE_WOT_PLUS_EXCLUSIVE_UNAVAILABLE", 
    "getVehClassRestrictions", 
    "getVehClassTags", 
    "inVehClassLimit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassTags

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION.inVehClassLimit

- Kind: method
- Signature: (cls, search)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "search"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BAN_IS_SET", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_NO_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MODE_IS_IN_PREANNOUNCE", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "MODE_SEASON_ENDED", 
    "QUALIFICATION_RESULTS_PROCESSING", 
    "UNDEFINED", 
    "VEHICLE_LIMITS", 
    "VEHICLE_WILL_BE_UNLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createPreviewVehiclesValidator", 
    "_createStateValidator", 
    "_createTutorialValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/actions_validator.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/actions_validator.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/actions_validator.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/actions_validator.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult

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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult", 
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

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult"
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult"
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult"
}

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.CurrentVehicleActionsValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.CurrentVehicleActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.CurrentVehicleActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.clear (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.update (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.isActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.showSurvey (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.surveyManager (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxActionsValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxActionsValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxActionsValidator — INHERITS → gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxStateValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxStateValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxStateValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxVehicleValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxVehicleValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxVehicleValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxVehicleValidator.validateForMapbox (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxVehicleValidator — INHERITS → gui.prb_control.entities.base.actions_validator.CurrentVehicleActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:23Z | runtime_introspection | Read-only REPL inventory: 95 symbols and 96 relationships.
