# visual_script_client.vehicle_mechanics_common runtime API

- Module: visual_script_client.vehicle_mechanics_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:16Z
- Symbols: 83
- Resources: 0

## Runtime symbols

### visual_script_client.vehicle_mechanics_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "ContainersListener", 
    "EDITOR_TYPE", 
    "IComponentLifeCycleListenerLogic", 
    "IMechanicStatesListenerLogic", 
    "IS_VS_EDITOR", 
    "IVehicleMechanicsTrackerListenerLogic", 
    "InitParam", 
    "MECHANIC_KEY_BY_NAME", 
    "SLOT_TYPE", 
    "UNKNOWN_VEHICLE_ID", 
    "VehicleMechanicEventsBlock", 
    "VehicleMechanicKey", 
    "VehicleMechanicLifeCycleEventsBlock", 
    "VehicleMechanicStateEventsBlock", 
    "VehicleMechanicsMeta", 
    "VehicleSelectableMechanicEventsBlock", 
    "VehiclesTrackingWatcher", 
    "absolute_import", 
    "buildStrKeysValue", 
    "cgf_helpers", 
    "dependencyImporter", 
    "eventHandler", 
    "mechanic_trackers", 
    "typing"
  ]
}

### visual_script_client.vehicle_mechanics_common.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.vehicle_mechanics_common.Block

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_getInitParams", 
    "_getSlots", 
    "_makeDataInputSlot", 
    "_makeDataOutputSlot", 
    "_makeEventInputSlot", 
    "_makeEventOutputSlot", 
    "_writeLog", 
    "blockId", 
    "captionText", 
    "isOnFinishScriptCallRequired", 
    "isOnStartScriptCallRequired", 
    "onFinishScript", 
    "onStartScript", 
    "planName", 
    "validate", 
    "validateAllRequired"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script_client.vehicle_mechanics_common.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "slotType", 
      "editorType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "slotType", 
      "fun"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "fun"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.ContainersListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo"
  ], 
  "bases": [
    "events_handler.EventsHandler", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener"
  ]
}

### visual_script_client.vehicle_mechanics_common.ContainersListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.ContainersListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.ContainersListener.subscribeTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.ContainersListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "events", 
      "raiseException"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/events_containers/common/containers/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.EDITOR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMPLEX_KEY_SELECTOR", 
    "ENUM_SELECTOR", 
    "NONE", 
    "STR_KEY_SELECTOR", 
    "VEHICLE_NAME_SELECTOR", 
    "VEHICLE_PRESET_SELECTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "onComponentAppearanceReady", 
    "onComponentAppearanceReset", 
    "onComponentAvatarReady", 
    "onComponentDestroyed", 
    "onComponentParamsCollected"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic.onComponentAppearanceReady

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic.onComponentAppearanceReset

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic.onComponentAvatarReady

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic.onComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic.onComponentParamsCollected

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick", 
    "onStateTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic.onStateTick

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.IS_VS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing", 
    "onMechanicComponentsUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_interfaces.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_interfaces.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_interfaces.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.InitParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.vehicle_mechanics_common.SLOT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.vehicle_mechanics_common.UNKNOWN_VEHICLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EVENTS_NAME", 
    "_VehicleMechanicEventsBlock__subscribe", 
    "_VehicleMechanicEventsBlock__unsubscribe", 
    "_getVehicleMechanicKey", 
    "blockAspects", 
    "captionText"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta", 
    "events_containers.common.containers.listener.ContainersListener", 
    "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic"
  ]
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock._VehicleMechanicEventsBlock__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock._VehicleMechanicEventsBlock__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "uniqueName"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicKey"
  ]
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicKey"
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_EVENTS_NAME", 
    "_onComponentAvatarReady", 
    "_onComponentDestroyed", 
    "_onComponentParamsCollected", 
    "onComponentAvatarReady", 
    "onComponentDestroyed", 
    "onComponentParamsCollected", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock", 
    "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
  ]
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock._onComponentAvatarReady

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock._onComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock._onComponentParamsCollected

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock.onComponentAvatarReady

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock.onComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock.onComponentParamsCollected

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_EVENTS_NAME", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing", 
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicsMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "blockCategory"
  ], 
  "bases": [
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script_client.vehicle_mechanics_common.VehicleMechanicsMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getInitParamMechanics", 
    "_getVehicleMechanicKey", 
    "initParams"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock._getInitParamMechanics

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getVehiclesTrackingCtrl", 
    "startCurrentVehicleMechanicsTracking", 
    "startVehicleMechanicsTracking", 
    "stopCurrentVehicleMechanicsTracking", 
    "stopVehicleMechanicsTracking"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher"
  ]
}

### visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher.getVehiclesTrackingCtrl

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_mixins.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher.startCurrentVehicleMechanicsTracking

- Kind: method
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehiclesTrackingWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_wrappers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher.startVehicleMechanicsTracking

- Kind: method
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehiclesTrackingWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_wrappers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher.stopCurrentVehicleMechanicsTracking

- Kind: method
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehiclesTrackingWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_wrappers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher.stopVehicleMechanicsTracking

- Kind: method
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehiclesTrackingWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_wrappers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.vehicle_mechanics_common.buildStrKeysValue

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.dependencyImporter

- Kind: function
- Signature: (*modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dependency.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_common.eventHandler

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/events_handler.py", 
    "first_line": 12, 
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

- visual_script_client.vehicle_mechanics_common.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.Block._getInitParams (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.Block._getSlots (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.Block._writeLog (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.Block.blockId (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.Block.captionText (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.Block.onStartScript (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.Block.planName (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.Block.validate (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.ContainersListener — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.ContainersListener — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.ContainersListener.subscribeTo (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.ContainersListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.ContainersListener — INHERITS → events_handler.EventsHandler (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.EDITOR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic.onComponentAppearanceReady (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic.onComponentAppearanceReset (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic.onComponentAvatarReady (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic.onComponentDestroyed (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic.onComponentParamsCollected (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.InitParam — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock._VehicleMechanicEventsBlock__subscribe (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock._VehicleMechanicEventsBlock__unsubscribe (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock.captionText (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock — INHERITS → gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock — INHERITS → vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock — INHERITS → visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicKey — DECLARES_PROPERTY → visual_script_client.vehicle_mechanics_common.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock._onComponentAvatarReady (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock._onComponentDestroyed (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock._onComponentParamsCollected (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock.onComponentAvatarReady (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock.onComponentDestroyed (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock.onComponentParamsCollected (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock.onMechanicComponentCatching (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock.onMechanicComponentReleasing (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock — INHERITS → events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock.onMechanicComponentCatching (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock.onMechanicComponentReleasing (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock.onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock.onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock.onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicsMeta — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleMechanicsMeta.blockCategory (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicsMeta — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock._getInitParamMechanics (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock.initParams (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher.getVehiclesTrackingCtrl (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher.startCurrentVehicleMechanicsTracking (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher.startVehicleMechanicsTracking (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher.stopCurrentVehicleMechanicsTracking (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher — DECLARES_METHOD → visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher.stopVehicleMechanicsTracking (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher — INHERITS → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common — IMPORTS → cgf_common.cgf_helpers (Runtime module namespace reference)
- visual_script_client.vehicle_mechanics_common — IMPORTS → typing (Runtime module namespace reference)
- visual_script_client.vehicle_mechanics_common — IMPORTS → vehicles.mechanics.mechanic_trackers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:16Z | runtime_introspection | Read-only REPL inventory: 83 symbols and 87 relationships.
