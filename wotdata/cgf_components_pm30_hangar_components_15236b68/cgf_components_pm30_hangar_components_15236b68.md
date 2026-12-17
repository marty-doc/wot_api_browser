# cgf_components.pm30_hangar_components runtime API

- Module: cgf_components.pm30_hangar_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:45Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### cgf_components.pm30_hangar_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "AssemblingStagesComponent", 
    "CGF", 
    "ComponentProperty", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "Fades", 
    "HangarOperationsComponent", 
    "HangarOperationsSystem", 
    "OPERATION", 
    "OPERATION_IDS_RANGE", 
    "PERSONAL_MISSIONS_SUB_HANGAR_IS_READY", 
    "PersonalMissionsSelectionComponent", 
    "STAGES_COMPONENT_FOR_OPERATION", 
    "STAGES_RANGE", 
    "SelectionComponent", 
    "Stages", 
    "VEHICLE_FOR_OPERATION", 
    "absolute_import", 
    "event_bus", 
    "g_eventBus", 
    "getComponentProperties", 
    "registerComponent", 
    "typing"
  ]
}

### cgf_components.pm30_hangar_components.AssemblingStagesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "cape", 
    "category", 
    "domain", 
    "editorTitle", 
    "stage_0", 
    "stage_0_fade", 
    "stage_1", 
    "stage_10", 
    "stage_10_fade", 
    "stage_11", 
    "stage_11_fade", 
    "stage_12", 
    "stage_12_fade", 
    "stage_13", 
    "stage_13_fade", 
    "stage_14", 
    "stage_14_fade", 
    "stage_15", 
    "stage_15_fade", 
    "stage_1_fade", 
    "stage_2", 
    "stage_2_fade", 
    "stage_3", 
    "stage_3_fade", 
    "stage_4", 
    "stage_4_fade", 
    "stage_5", 
    "stage_5_fade", 
    "stage_6", 
    "stage_6_fade", 
    "stage_7", 
    "stage_7_fade", 
    "stage_8", 
    "stage_8_fade", 
    "stage_9", 
    "stage_9_fade", 
    "support"
  ], 
  "bases": [
    "cgf_components.pm30_hangar_components.Stages"
  ]
}

### cgf_components.pm30_hangar_components.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.pm30_hangar_components.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.pm30_hangar_components.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.pm30_hangar_components.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.pm30_hangar_components.ComponentProperty"
}

### cgf_components.pm30_hangar_components.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.pm30_hangar_components.ComponentProperty"
}

### cgf_components.pm30_hangar_components.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.pm30_hangar_components.ComponentProperty"
}

### cgf_components.pm30_hangar_components.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.pm30_hangar_components.ComponentProperty"
}

### cgf_components.pm30_hangar_components.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.pm30_hangar_components.Fades

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "stage_0_fade", 
    "stage_10_fade", 
    "stage_11_fade", 
    "stage_12_fade", 
    "stage_13_fade", 
    "stage_14_fade", 
    "stage_15_fade", 
    "stage_1_fade", 
    "stage_2_fade", 
    "stage_3_fade", 
    "stage_4_fade", 
    "stage_5_fade", 
    "stage_6_fade", 
    "stage_7_fade", 
    "stage_8_fade", 
    "stage_9_fade"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.pm30_hangar_components.HangarOperationsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "getOperationObject", 
    "operation10", 
    "operation11", 
    "operation8", 
    "operation9"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.pm30_hangar_components.HangarOperationsComponent.getOperationObject

- Kind: method
- Signature: (self, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "operationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.pm30_hangar_components.HangarOperationsSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "HangarOperationActivated", 
    "HangarOperationDeactivated", 
    "HangarOperationIterate", 
    "MissionSelectionActivated", 
    "MissionSelectionDeactivated", 
    "Reactions", 
    "StagesAccess", 
    "addTimer", 
    "getStagesForOperation", 
    "getVehicleForOperation", 
    "onHangarOperationAdded", 
    "onHangarOperationRemoved", 
    "onSelectionAdded", 
    "onSelectionRemoved", 
    "onVehicleClickAction", 
    "setStagesForOperation", 
    "setVehicleGOForOperation", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.pm30_hangar_components.HangarOperationsSystem.addTimer

- Kind: method
- Signature: (self, timerName, duration, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "timerName", 
      "duration", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.pm30_hangar_components.HangarOperationsSystem.getStagesForOperation

- Kind: method
- Signature: (self, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "operationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.pm30_hangar_components.HangarOperationsSystem.getVehicleForOperation

- Kind: method
- Signature: (self, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "operationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.pm30_hangar_components.HangarOperationsSystem.onHangarOperationAdded

- Kind: method
- Signature: (self, hangarOperationsComponent, stagesAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hangarOperationsComponent", 
      "stagesAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.pm30_hangar_components.HangarOperationsSystem.onHangarOperationRemoved

- Kind: method
- Signature: (self, stagesAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stagesAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.pm30_hangar_components.HangarOperationsSystem.onSelectionAdded

- Kind: method
- Signature: (self, selectionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.pm30_hangar_components.HangarOperationsSystem.onSelectionRemoved

- Kind: method
- Signature: (self, selectionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.pm30_hangar_components.HangarOperationsSystem.onVehicleClickAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.pm30_hangar_components.HangarOperationsSystem.setStagesForOperation

- Kind: method
- Signature: (self, stagesAccess, operationID, vehicleGO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "stagesAccess", 
      "operationID", 
      "vehicleGO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.pm30_hangar_components.HangarOperationsSystem.setVehicleGOForOperation

- Kind: method
- Signature: (self, operationID, vehicleGO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "operationID", 
      "vehicleGO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.pm30_hangar_components.HangarOperationsSystem.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.pm30_hangar_components.HangarOperationsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.pm30_hangar_components.OPERATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### cgf_components.pm30_hangar_components.PERSONAL_MISSIONS_SUB_HANGAR_IS_READY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### cgf_components.pm30_hangar_components.PersonalMissionsSelectionComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.pm30_hangar_components.STAGES_COMPONENT_FOR_OPERATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### cgf_components.pm30_hangar_components.SelectionComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "highlight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.pm30_hangar_components.Stages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "stage_0", 
    "stage_1", 
    "stage_10", 
    "stage_11", 
    "stage_12", 
    "stage_13", 
    "stage_14", 
    "stage_15", 
    "stage_2", 
    "stage_3", 
    "stage_4", 
    "stage_5", 
    "stage_6", 
    "stage_7", 
    "stage_8", 
    "stage_9"
  ], 
  "bases": [
    "cgf_components.pm30_hangar_components.Fades"
  ]
}

### cgf_components.pm30_hangar_components.VEHICLE_FOR_OPERATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### cgf_components.pm30_hangar_components.getComponentProperties

- Kind: function
- Signature: (stageKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "stageKey"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.pm30_hangar_components.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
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

- cgf_components.pm30_hangar_components.AssemblingStagesComponent — INHERITS → cgf_components.pm30_hangar_components.Stages (Runtime class __bases__)
- cgf_components.pm30_hangar_components.ComponentProperty — DECLARES_METHOD → cgf_components.pm30_hangar_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.pm30_hangar_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.pm30_hangar_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components.pm30_hangar_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.pm30_hangar_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.pm30_hangar_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.pm30_hangar_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components.pm30_hangar_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.pm30_hangar_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.pm30_hangar_components.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.pm30_hangar_components.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.pm30_hangar_components.Fades — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.pm30_hangar_components.HangarOperationsComponent — DECLARES_METHOD → cgf_components.pm30_hangar_components.HangarOperationsComponent.getOperationObject (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.pm30_hangar_components.HangarOperationsSystem — DECLARES_METHOD → cgf_components.pm30_hangar_components.HangarOperationsSystem.addTimer (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem — DECLARES_METHOD → cgf_components.pm30_hangar_components.HangarOperationsSystem.getStagesForOperation (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem — DECLARES_METHOD → cgf_components.pm30_hangar_components.HangarOperationsSystem.getVehicleForOperation (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem — DECLARES_METHOD → cgf_components.pm30_hangar_components.HangarOperationsSystem.onHangarOperationAdded (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem — DECLARES_METHOD → cgf_components.pm30_hangar_components.HangarOperationsSystem.onHangarOperationRemoved (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem — DECLARES_METHOD → cgf_components.pm30_hangar_components.HangarOperationsSystem.onSelectionAdded (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem — DECLARES_METHOD → cgf_components.pm30_hangar_components.HangarOperationsSystem.onSelectionRemoved (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem — DECLARES_METHOD → cgf_components.pm30_hangar_components.HangarOperationsSystem.onVehicleClickAction (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem — DECLARES_METHOD → cgf_components.pm30_hangar_components.HangarOperationsSystem.setStagesForOperation (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem — DECLARES_METHOD → cgf_components.pm30_hangar_components.HangarOperationsSystem.setVehicleGOForOperation (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem — DECLARES_METHOD → cgf_components.pm30_hangar_components.HangarOperationsSystem.tick (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem — DECLARES_METHOD → cgf_components.pm30_hangar_components.HangarOperationsSystem.update (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.pm30_hangar_components.PersonalMissionsSelectionComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.pm30_hangar_components.SelectionComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.pm30_hangar_components.Stages — INHERITS → cgf_components.pm30_hangar_components.Fades (Runtime class __bases__)
- cgf_components.pm30_hangar_components — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.pm30_hangar_components — IMPORTS → Event (Runtime module namespace reference)
- cgf_components.pm30_hangar_components — IMPORTS → gui.shared.event_bus (Runtime module namespace reference)
- cgf_components.pm30_hangar_components — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:45Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 31 relationships.
