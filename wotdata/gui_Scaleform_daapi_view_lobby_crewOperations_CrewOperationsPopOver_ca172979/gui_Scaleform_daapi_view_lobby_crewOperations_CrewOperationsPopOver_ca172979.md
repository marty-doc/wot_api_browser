# gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver runtime API

- Module: gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:30:29Z
- Symbols: 336
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "BigWorld", 
    "CREW_OPERATIONS", 
    "CrewOperationsPopOver", 
    "CrewOperationsPopOverMeta", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "NotificationPriorityLevel", 
    "OPERATION_DROP_IN_BARRACK", 
    "OPERATION_RETRAIN", 
    "OPERATION_RETURN", 
    "SystemMessages", 
    "TankmanAutoReturn", 
    "TankmanReturn", 
    "Vehicle", 
    "VehicleAutoReturnProcessor", 
    "absolute_import", 
    "decorators", 
    "dependency", 
    "factory", 
    "g_clientUpdateManager", 
    "g_currentVehicle", 
    "getLowEfficiencyCrew", 
    "i18n", 
    "prb_getters", 
    "showRetrainMassiveDialog", 
    "showRetrainSingleDialog"
  ]
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CREW_OPERATIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "CREWBOOKS_BUTTON_LABEL", 
    "CREWBOOKS_DESCRIPTION", 
    "CREWBOOKS_ERROR_LOCKED", 
    "CREWBOOKS_TITLE", 
    "CREWBOOKS_TUTORIAL_CREWOPERATIONS", 
    "CREWBOOKS_TUTORIAL_READBOOK", 
    "CREWBOOKS_WARNING_MEMBERSINBATTLE_TOOLTIP", 
    "CREWBOOKS_WARNING_MEMBERSINBATTLE_TOOLTIP_BODY", 
    "CREWBOOKS_WARNING_MEMBERSINBATTLE_TOOLTIP_HEADER", 
    "CREWOPERATIONS_BTN_TOOLTIP_BODY", 
    "CREWOPERATIONS_BTN_TOOLTIP_HEADER", 
    "DROPINBARRACK_BUTTON_LABEL", 
    "DROPINBARRACK_DESCRIPTION", 
    "DROPINBARRACK_ERROR_NOCREW", 
    "DROPINBARRACK_TITLE", 
    "DROPINBARRACK_WARNING_CREWISLOCKED_TOOLTIP", 
    "DROPINBARRACK_WARNING_CREWISLOCKED_TOOLTIP_BODY", 
    "DROPINBARRACK_WARNING_CREWISLOCKED_TOOLTIP_HEADER", 
    "DROPINBARRACK_WARNING_INBATTLE_TOOLTIP", 
    "DROPINBARRACK_WARNING_INBATTLE_TOOLTIP_BODY", 
    "DROPINBARRACK_WARNING_INBATTLE_TOOLTIP_HEADER", 
    "DROPINBARRACK_WARNING_NOSPACE_TOOLTIP", 
    "DROPINBARRACK_WARNING_NOSPACE_TOOLTIP_BODY", 
    "DROPINBARRACK_WARNING_NOSPACE_TOOLTIP_HEADER", 
    "RETRAIN_BUTTON_LABEL", 
    "RETRAIN_DESCRIPTION", 
    "RETRAIN_ERROR_ALREADYRETRAINED", 
    "RETRAIN_ERROR_LOCKED", 
    "RETRAIN_ERROR_NOCREW", 
    "RETRAIN_TITLE", 
    "RETURN_BUTTON_LABEL", 
    "RETURN_DESCRIPTION", 
    "RETURN_ERROR_ALLDEMOBILIZED", 
    "RETURN_ERROR_ALREADYONPLACES", 
    "RETURN_ERROR_NOPREVIOUS", 
    "RETURN_ERROR_VEHICLEINBATTLE", 
    "RETURN_TITLE", 
    "RETURN_TOGGLE_DESCRIPTION", 
    "RETURN_TOGGLE_LABEL", 
    "RETURN_WARNING_MEMBERDEMOBILIZED_TOOLTIP", 
    "RETURN_WARNING_MEMBERDEMOBILIZED_TOOLTIP_BODY", 
    "RETURN_WARNING_MEMBERDEMOBILIZED_TOOLTIP_HEADER", 
    "RETURN_WARNING_MEMBERSINBATTLE_TOOLTIP", 
    "RETURN_WARNING_MEMBERSINBATTLE_TOOLTIP_BODY", 
    "RETURN_WARNING_MEMBERSINBATTLE_TOOLTIP_HEADER", 
    "WINDOW_TITLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_CrewOperationsPopOver__autoReturnToggleSwitch", 
    "_CrewOperationsPopOver__getDropInBarrackOperationData", 
    "_CrewOperationsPopOver__getInitCrewOperationObject", 
    "_CrewOperationsPopOver__getRetrainOperationData", 
    "_CrewOperationsPopOver__getReturnOperationData", 
    "_CrewOperationsPopOver__isNoCrew", 
    "_CrewOperationsPopOver__isNotEnoughSpaceInBarrack", 
    "_CrewOperationsPopOver__isTopCrewForCurrentVehicle", 
    "_CrewOperationsPopOver__processReturnCrew", 
    "_CrewOperationsPopOver__unitMgrOnUnitLeft", 
    "_CrewOperationsPopOver__unloadCrew", 
    "_CrewOperationsPopOver__update", 
    "_ctxData", 
    "_destroy", 
    "_dispose", 
    "_populate", 
    "invokeOperation", 
    "itemsCache", 
    "onInventoryUpdate", 
    "onToggleClick", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__autoReturnToggleSwitch

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__getDropInBarrackOperationData

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/crewOperations/CrewOperationsPopOver.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__getInitCrewOperationObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "operationId", 
      "errorId", 
      "warningId", 
      "operationAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/crewOperations/CrewOperationsPopOver.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__getRetrainOperationData

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/crewOperations/CrewOperationsPopOver.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__getReturnOperationData

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/crewOperations/CrewOperationsPopOver.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__isNoCrew

- Kind: method
- Signature: (self, crew)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "crew"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/crewOperations/CrewOperationsPopOver.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__isNotEnoughSpaceInBarrack

- Kind: method
- Signature: (self, crew)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "crew"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/crewOperations/CrewOperationsPopOver.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__isTopCrewForCurrentVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/crewOperations/CrewOperationsPopOver.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__processReturnCrew

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__unitMgrOnUnitLeft

- Kind: method
- Signature: (self, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/crewOperations/CrewOperationsPopOver.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__unloadCrew

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/crewOperations/CrewOperationsPopOver.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/crewOperations/CrewOperationsPopOver.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/crewOperations/CrewOperationsPopOver.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/crewOperations/CrewOperationsPopOver.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/crewOperations/CrewOperationsPopOver.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver.invokeOperation

- Kind: method
- Signature: (self, operationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "operationName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/crewOperations/CrewOperationsPopOver.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver.onInventoryUpdate

- Kind: method
- Signature: (self, invDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/crewOperations/CrewOperationsPopOver.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver.onToggleClick

- Kind: method
- Signature: (self, operationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "operationName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/crewOperations/CrewOperationsPopOver.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/crewOperations/CrewOperationsPopOver.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_updateS", 
    "invokeOperation", 
    "onToggleClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta.as_updateS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrewOperationsPopOverMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta.invokeOperation

- Kind: method
- Signature: (self, operationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "operationName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrewOperationsPopOverMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta.onToggleClick

- Kind: method
- Signature: (self, operationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "operationName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrewOperationsPopOverMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.NotificationPriorityLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.OPERATION_DROP_IN_BARRACK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.OPERATION_RETRAIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.OPERATION_RETURN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanAutoReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.tankman.TankmanReturn"
  ]
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanAutoReturn._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanAutoReturn", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanAutoReturn._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanAutoReturn", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler", 
    "vehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.VehicleAutoReturnProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor"
  ]
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.VehicleAutoReturnProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.VehicleAutoReturnProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.VehicleAutoReturnProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.VehicleAutoReturnProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.g_currentVehicle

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

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.getLowEfficiencyCrew

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 3204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.showRetrainMassiveDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.showRetrainSingleDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CREW_OPERATIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta.as_updateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta.invokeOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta.onToggleClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__autoReturnToggleSwitch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__getDropInBarrackOperationData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__getInitCrewOperationObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__getRetrainOperationData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__getReturnOperationData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__isNoCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__isNotEnoughSpaceInBarrack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__isTopCrewForCurrentVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__processReturnCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__unitMgrOnUnitLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__unloadCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver.invokeOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver.onInventoryUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver.onToggleClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver — INHERITS → gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.NotificationPriorityLevel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanAutoReturn — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanAutoReturn._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanAutoReturn — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanAutoReturn._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanAutoReturn — INHERITS → gui.shared.gui_items.processors.tankman.TankmanReturn (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn.vehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.VehicleAutoReturnProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.VehicleAutoReturnProcessor._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.VehicleAutoReturnProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.VehicleAutoReturnProcessor._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.VehicleAutoReturnProcessor — INHERITS → gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._buildCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._getDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._getShortInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._sortByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.clearCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.copyCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getRentPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getShopIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasLockMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.initCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.installPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isGroupReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.mayRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.mayRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.setCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.setOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.battleAbilities (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.battleBoosters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.bonuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.buyPrices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.canSell (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.canTradeIn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.canTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.chassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.clanLock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.compactDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.consumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.crew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.crewIndices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.discountPercentage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.engine (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.fuelTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.fullDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.groupIDs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.gun (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasConsumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasShells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.health (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.iconContour (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.iconSmall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.iconUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.invID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAlive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isBroken (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCollectible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCrewFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isDisabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isEvent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isExternalRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isFavorite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isFullyElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isInBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isInUnit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isModeHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isObserver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPurchased (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRentable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRented (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isScout (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isSecret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isSelected (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTelecom (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isWotPlus (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isXPToTman (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.lastCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.level (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.lock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.longUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.minRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.minRentPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.miscAttrs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.modelState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.modules (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.optDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.outfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.postProgression (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.radio (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentCompensation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.repairCost (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.restorePrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.role (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.roleActions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.roleLabel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.searchableUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.setupLayouts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.shells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.shortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.tags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.turret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.typeDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.typeUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.unlockedBy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.xp (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:30:29Z | runtime_introspection | Read-only REPL inventory: 336 symbols and 336 relationships.
