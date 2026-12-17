# battleground.loot_drop_object runtime API

- Module: battleground.loot_drop_object
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:41Z
- Symbols: 161
- Resources: 0

## Runtime symbols

### battleground.loot_drop_object

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "AnimationSequence", 
    "BigWorld", 
    "BomberDesc", 
    "CGF", 
    "CallbackDelayer", 
    "Component", 
    "ComponentController", 
    "ComponentDescriptor", 
    "ComponentDescriptorTyped", 
    "CompoundBomber", 
    "CurveControlPoint", 
    "DescendSimulator", 
    "DropPlane", 
    "Easing", 
    "Event", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "ISelfAssembler", 
    "Loader", 
    "Math", 
    "ModelComponent", 
    "ParachuteCargo", 
    "PlaneLootAirdrop", 
    "PlaneLootAirdropSystem", 
    "SequenceComponent", 
    "absolute_import", 
    "dependency", 
    "division", 
    "loadComponentSystem", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "random"
  ]
}

### battleground.loot_drop_object.BomberDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BomberDesc(modelName, soundEvent, initPointA, initPointB, flyAnimation)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "flyAnimation", 
    "initPointA", 
    "initPointB", 
    "modelName", 
    "soundEvent"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### battleground.loot_drop_object.BomberDesc._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.BomberDesc", 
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

### battleground.loot_drop_object.BomberDesc._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BomberDesc object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.BomberDesc", 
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

### battleground.loot_drop_object.BomberDesc._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BomberDesc object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.BomberDesc", 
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

### battleground.loot_drop_object.BomberDesc.flyAnimation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.BomberDesc"
}

### battleground.loot_drop_object.BomberDesc.initPointA

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.BomberDesc"
}

### battleground.loot_drop_object.BomberDesc.initPointB

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.BomberDesc"
}

### battleground.loot_drop_object.BomberDesc.modelName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.BomberDesc"
}

### battleground.loot_drop_object.BomberDesc.soundEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.BomberDesc"
}

### battleground.loot_drop_object.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### battleground.loot_drop_object.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battleground.loot_drop_object.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battleground.loot_drop_object.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.Component

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "activate", 
    "deactivate", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.loot_drop_object.Component.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.Component", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.Component.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.Component", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.Component.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.Component", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.ComponentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "activate", 
    "addComponent", 
    "deactivate", 
    "destroy", 
    "registerComponent", 
    "removeComponent", 
    "reset", 
    "touchDescriptor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.loot_drop_object.ComponentController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.ComponentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.ComponentController.addComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.ComponentController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.ComponentController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.ComponentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.ComponentController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.ComponentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.ComponentController.registerComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.ComponentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.ComponentController.removeComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.ComponentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.ComponentController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.ComponentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.ComponentController.touchDescriptor

- Kind: method
- Signature: (self, descriptorName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.ComponentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptorName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.ComponentDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_ComponentDescriptor__isIterable", 
    "_ComponentDescriptor__setValue"
  ], 
  "bases": [
    "components_base.auto_properties.AutoProperty"
  ]
}

### battleground.loot_drop_object.ComponentDescriptor._ComponentDescriptor__isIterable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.ComponentDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_descriptor.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.ComponentDescriptor._ComponentDescriptor__setValue

- Kind: method
- Signature: (self, instance, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.ComponentDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "instance", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_descriptor.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.ComponentDescriptorTyped

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "components_base.component_descriptor.ComponentDescriptor"
  ]
}

### battleground.loot_drop_object.CompoundBomber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_CompoundBomber__onFlightStarted", 
    "_loadRes", 
    "_onAttackEnded", 
    "_onModelLoaded", 
    "destroy", 
    "setTrigger", 
    "tick"
  ], 
  "bases": [
    "BombersWing.Bomber"
  ]
}

### battleground.loot_drop_object.CompoundBomber._CompoundBomber__onFlightStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.CompoundBomber", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.CompoundBomber._loadRes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.CompoundBomber", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.CompoundBomber._onAttackEnded

- Kind: method
- Signature: (self, position, velocity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.CompoundBomber", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "position", 
      "velocity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.CompoundBomber._onModelLoaded

- Kind: method
- Signature: (self, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.CompoundBomber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceRefs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.CompoundBomber.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.CompoundBomber", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.CompoundBomber.setTrigger

- Kind: method
- Signature: (self, triggerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.CompoundBomber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "triggerName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.CompoundBomber.tick

- Kind: method
- Signature: (self, currentTime, timeDelta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.CompoundBomber", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentTime", 
      "timeDelta"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.CurveControlPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CurveControlPoint(position, direction, time)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "direction", 
    "position", 
    "time"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### battleground.loot_drop_object.CurveControlPoint._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.CurveControlPoint", 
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

### battleground.loot_drop_object.CurveControlPoint._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CurveControlPoint object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.CurveControlPoint", 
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

### battleground.loot_drop_object.CurveControlPoint._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CurveControlPoint object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.CurveControlPoint", 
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

### battleground.loot_drop_object.CurveControlPoint.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.CurveControlPoint"
}

### battleground.loot_drop_object.CurveControlPoint.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.CurveControlPoint"
}

### battleground.loot_drop_object.CurveControlPoint.time

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.CurveControlPoint"
}

### battleground.loot_drop_object.DescendSimulator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "matrix", 
    "tick"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

### battleground.loot_drop_object.DescendSimulator.matrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.DescendSimulator"
}

### battleground.loot_drop_object.DescendSimulator.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.DescendSimulator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.DropPlane

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ARRIVAL_TRAJECTORY_INCLINATION", 
    "ARRIVAL_VECTOR", 
    "CLOSE_CARGO_ANIMATION_TRIGGER", 
    "DEPARTURE_TRAJECTORY_INCLINATION", 
    "DEPARTURE_VECTOR", 
    "FLIGHT_SPEED", 
    "FLY_TIME_AFTER_DROP", 
    "FLY_TIME_BEFORE_DROP", 
    "OPEN_CARGO_ANIMATION_TRIGGER", 
    "TimingConfig", 
    "UNLOAD_ANIMATION_TIME", 
    "_DropPlane__closeCargo", 
    "_DropPlane__dynamicObjectsCache", 
    "_DropPlane__openCargo", 
    "_DropPlane__sessionProvider", 
    "activate", 
    "deactivate", 
    "destroy", 
    "flightYaw", 
    "tick"
  ], 
  "bases": [
    "components_base.component.Component", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### battleground.loot_drop_object.DropPlane._DropPlane__closeCargo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.DropPlane", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.DropPlane._DropPlane__openCargo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.DropPlane", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.DropPlane.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.DropPlane", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.DropPlane.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.DropPlane", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.DropPlane.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.DropPlane", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.DropPlane.flightYaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.DropPlane"
}

### battleground.loot_drop_object.DropPlane.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.DropPlane", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.Easing

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "a", 
    "b", 
    "exponentialEasing", 
    "linearEasing", 
    "reset", 
    "squareEasing", 
    "squareEasingInOut", 
    "stopped", 
    "t", 
    "update", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.loot_drop_object.Easing.a

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.Easing"
}

### battleground.loot_drop_object.Easing.b

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.Easing"
}

### battleground.loot_drop_object.Easing.exponentialEasing

- Kind: method
- Signature: (start, end, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.Easing", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "start", 
      "end", 
      "duration"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/math_utils.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.Easing.linearEasing

- Kind: method
- Signature: (a, b, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.Easing", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "a", 
      "b", 
      "duration"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/math_utils.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.Easing.reset

- Kind: method
- Signature: (self, a, b, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.Easing", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "a", 
      "b", 
      "duration"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/math_utils.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.Easing.squareEasing

- Kind: method
- Signature: (a, b, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.Easing", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "a", 
      "b", 
      "duration"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/math_utils.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.Easing.squareEasingInOut

- Kind: method
- Signature: (start, end, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.Easing", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "start", 
      "end", 
      "duration"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/math_utils.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.Easing.stopped

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.Easing"
}

### battleground.loot_drop_object.Easing.t

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.Easing"
}

### battleground.loot_drop_object.Easing.update

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.Easing", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deltaTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/math_utils.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.Easing.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.Easing"
}

### battleground.loot_drop_object.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### battleground.loot_drop_object.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleDynamicObjectsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.loot_drop_object.IBattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 3, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "feature"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.loot_drop_object.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

### battleground.loot_drop_object.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

### battleground.loot_drop_object.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

### battleground.loot_drop_object.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

### battleground.loot_drop_object.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

### battleground.loot_drop_object.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

### battleground.loot_drop_object.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.ISelfAssembler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "assembleOnLoad"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.loot_drop_object.ISelfAssembler.assembleOnLoad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.ISelfAssembler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/battleground/iself_assembler.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.Loader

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

### battleground.loot_drop_object.ModelComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "activate", 
    "attach", 
    "compoundModel", 
    "deactivate", 
    "detach", 
    "position", 
    "setMotor", 
    "setPosition"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

### battleground.loot_drop_object.ModelComponent.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.ModelComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.ModelComponent.attach

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.ModelComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "attachment", 
      "offset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.ModelComponent.compoundModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.ModelComponent"
}

### battleground.loot_drop_object.ModelComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.ModelComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.ModelComponent.detach

- Kind: method
- Signature: (self, attachment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.ModelComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attachment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.ModelComponent.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.ModelComponent"
}

### battleground.loot_drop_object.ModelComponent.setMotor

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.ModelComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "matrix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.ModelComponent.setPosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.ModelComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.ParachuteCargo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "LANDING_ANIMATION_TRIGGER_OFFSET", 
    "LANDING_TRIGGER", 
    "_ParachuteCargo__animateLanding", 
    "activate", 
    "deactivate", 
    "descendSimulator", 
    "destroy", 
    "landingAnimation", 
    "model", 
    "tick"
  ], 
  "bases": [
    "components_base.component_controller.ComponentController", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### battleground.loot_drop_object.ParachuteCargo._ParachuteCargo__animateLanding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.ParachuteCargo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.ParachuteCargo.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.ParachuteCargo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.ParachuteCargo.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.ParachuteCargo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.ParachuteCargo.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.ParachuteCargo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.ParachuteCargo.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.ParachuteCargo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.PlaneLootAirdrop

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DESCEND_TIME", 
    "DROP_ALTITUDE", 
    "FLY_TIME_AFTER_DROP", 
    "FLY_TIME_BEFORE_DROP", 
    "POST_DELIVERY_CARGO_LIFETIME", 
    "_PlaneLootAirdrop__dropCrate", 
    "_PlaneLootAirdrop__dynamicObjectsCache", 
    "_PlaneLootAirdrop__killCargo", 
    "_PlaneLootAirdrop__launchPlane", 
    "_PlaneLootAirdrop__onCargoLoad", 
    "_PlaneLootAirdrop__processFlightEnd", 
    "_PlaneLootAirdrop__sessionProvider", 
    "destroy", 
    "domain", 
    "start"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer", 
    "battleground.iself_assembler.ISelfAssembler"
  ]
}

### battleground.loot_drop_object.PlaneLootAirdrop._PlaneLootAirdrop__dropCrate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.PlaneLootAirdrop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.PlaneLootAirdrop._PlaneLootAirdrop__killCargo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.PlaneLootAirdrop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.PlaneLootAirdrop._PlaneLootAirdrop__launchPlane

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.PlaneLootAirdrop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.PlaneLootAirdrop._PlaneLootAirdrop__onCargoLoad

- Kind: method
- Signature: (self, cargo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.PlaneLootAirdrop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cargo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.PlaneLootAirdrop._PlaneLootAirdrop__processFlightEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.PlaneLootAirdrop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.PlaneLootAirdrop.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.PlaneLootAirdrop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.PlaneLootAirdrop.start

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.PlaneLootAirdrop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battleground.loot_drop_object.PlaneLootAirdropSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DropPlaneIterate", 
    "ParachuteCargoActivate", 
    "ParachuteCargoDeactivate", 
    "ParachuteCargoIterate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battleground.loot_drop_object.PlaneLootAirdropSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.PlaneLootAirdropSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.SequenceComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_SequenceComponent__startUnchecked", 
    "_SequenceComponent__stopUnchecked", 
    "bindAsTerrainEffect", 
    "bindToCompound", 
    "bindToModel", 
    "createTerrainEffect", 
    "deactivate", 
    "destroy", 
    "disable", 
    "enable", 
    "sequenceAnimator", 
    "setTrigger", 
    "start", 
    "stop", 
    "unbind"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

### battleground.loot_drop_object.SequenceComponent._SequenceComponent__startUnchecked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.SequenceComponent._SequenceComponent__stopUnchecked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.SequenceComponent.bindAsTerrainEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "spaceId", 
      "scale", 
      "loopCount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.SequenceComponent.bindToCompound

- Kind: method
- Signature: (self, compound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compound"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.SequenceComponent.bindToModel

- Kind: method
- Signature: (self, model, spaceId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "spaceId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.SequenceComponent.createTerrainEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "scale", 
      "loopCount", 
      "rotation"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.SequenceComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.SequenceComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.SequenceComponent.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.SequenceComponent.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.SequenceComponent.sequenceAnimator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.SequenceComponent"
}

### battleground.loot_drop_object.SequenceComponent.setTrigger

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.SequenceComponent.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.SequenceComponent.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.SequenceComponent.unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.loadComponentSystem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "componentSystem", 
      "callback", 
      "resourceMapping", 
      "forceForegroundLoad"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/battleground/component_loading.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.loot_drop_object.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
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

- battleground.loot_drop_object.BomberDesc — DECLARES_METHOD → battleground.loot_drop_object.BomberDesc._asdict (Runtime class dictionary)
- battleground.loot_drop_object.BomberDesc — DECLARES_METHOD → battleground.loot_drop_object.BomberDesc._make (Runtime class dictionary)
- battleground.loot_drop_object.BomberDesc — DECLARES_METHOD → battleground.loot_drop_object.BomberDesc._replace (Runtime class dictionary)
- battleground.loot_drop_object.BomberDesc — DECLARES_PROPERTY → battleground.loot_drop_object.BomberDesc.flyAnimation (Runtime property descriptor)
- battleground.loot_drop_object.BomberDesc — DECLARES_PROPERTY → battleground.loot_drop_object.BomberDesc.initPointA (Runtime property descriptor)
- battleground.loot_drop_object.BomberDesc — DECLARES_PROPERTY → battleground.loot_drop_object.BomberDesc.initPointB (Runtime property descriptor)
- battleground.loot_drop_object.BomberDesc — DECLARES_PROPERTY → battleground.loot_drop_object.BomberDesc.modelName (Runtime property descriptor)
- battleground.loot_drop_object.BomberDesc — DECLARES_PROPERTY → battleground.loot_drop_object.BomberDesc.soundEvent (Runtime property descriptor)
- battleground.loot_drop_object.BomberDesc — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battleground.loot_drop_object.CallbackDelayer — DECLARES_METHOD → battleground.loot_drop_object.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- battleground.loot_drop_object.CallbackDelayer — DECLARES_METHOD → battleground.loot_drop_object.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- battleground.loot_drop_object.CallbackDelayer — DECLARES_METHOD → battleground.loot_drop_object.CallbackDelayer.delayCallback (Runtime class dictionary)
- battleground.loot_drop_object.CallbackDelayer — DECLARES_METHOD → battleground.loot_drop_object.CallbackDelayer.destroy (Runtime class dictionary)
- battleground.loot_drop_object.CallbackDelayer — DECLARES_METHOD → battleground.loot_drop_object.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- battleground.loot_drop_object.CallbackDelayer — DECLARES_METHOD → battleground.loot_drop_object.CallbackDelayer.stopCallback (Runtime class dictionary)
- battleground.loot_drop_object.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- battleground.loot_drop_object.ComponentController — DECLARES_METHOD → battleground.loot_drop_object.ComponentController.activate (Runtime class dictionary)
- battleground.loot_drop_object.ComponentController — DECLARES_METHOD → battleground.loot_drop_object.ComponentController.addComponent (Runtime class dictionary)
- battleground.loot_drop_object.ComponentController — DECLARES_METHOD → battleground.loot_drop_object.ComponentController.deactivate (Runtime class dictionary)
- battleground.loot_drop_object.ComponentController — DECLARES_METHOD → battleground.loot_drop_object.ComponentController.destroy (Runtime class dictionary)
- battleground.loot_drop_object.ComponentController — DECLARES_METHOD → battleground.loot_drop_object.ComponentController.registerComponent (Runtime class dictionary)
- battleground.loot_drop_object.ComponentController — DECLARES_METHOD → battleground.loot_drop_object.ComponentController.removeComponent (Runtime class dictionary)
- battleground.loot_drop_object.ComponentController — DECLARES_METHOD → battleground.loot_drop_object.ComponentController.reset (Runtime class dictionary)
- battleground.loot_drop_object.ComponentController — DECLARES_METHOD → battleground.loot_drop_object.ComponentController.touchDescriptor (Runtime class dictionary)
- battleground.loot_drop_object.ComponentController — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.loot_drop_object.ComponentDescriptorTyped — INHERITS → components_base.component_descriptor.ComponentDescriptor (Runtime class __bases__)
- battleground.loot_drop_object.ComponentDescriptor — DECLARES_METHOD → battleground.loot_drop_object.ComponentDescriptor._ComponentDescriptor__isIterable (Runtime class dictionary)
- battleground.loot_drop_object.ComponentDescriptor — DECLARES_METHOD → battleground.loot_drop_object.ComponentDescriptor._ComponentDescriptor__setValue (Runtime class dictionary)
- battleground.loot_drop_object.ComponentDescriptor — INHERITS → components_base.auto_properties.AutoProperty (Runtime class __bases__)
- battleground.loot_drop_object.Component — DECLARES_METHOD → battleground.loot_drop_object.Component.activate (Runtime class dictionary)
- battleground.loot_drop_object.Component — DECLARES_METHOD → battleground.loot_drop_object.Component.deactivate (Runtime class dictionary)
- battleground.loot_drop_object.Component — DECLARES_METHOD → battleground.loot_drop_object.Component.destroy (Runtime class dictionary)
- battleground.loot_drop_object.Component — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.loot_drop_object.CompoundBomber — DECLARES_METHOD → battleground.loot_drop_object.CompoundBomber._CompoundBomber__onFlightStarted (Runtime class dictionary)
- battleground.loot_drop_object.CompoundBomber — DECLARES_METHOD → battleground.loot_drop_object.CompoundBomber._loadRes (Runtime class dictionary)
- battleground.loot_drop_object.CompoundBomber — DECLARES_METHOD → battleground.loot_drop_object.CompoundBomber._onAttackEnded (Runtime class dictionary)
- battleground.loot_drop_object.CompoundBomber — DECLARES_METHOD → battleground.loot_drop_object.CompoundBomber._onModelLoaded (Runtime class dictionary)
- battleground.loot_drop_object.CompoundBomber — DECLARES_METHOD → battleground.loot_drop_object.CompoundBomber.destroy (Runtime class dictionary)
- battleground.loot_drop_object.CompoundBomber — DECLARES_METHOD → battleground.loot_drop_object.CompoundBomber.setTrigger (Runtime class dictionary)
- battleground.loot_drop_object.CompoundBomber — DECLARES_METHOD → battleground.loot_drop_object.CompoundBomber.tick (Runtime class dictionary)
- battleground.loot_drop_object.CompoundBomber — INHERITS → BombersWing.Bomber (Runtime class __bases__)
- battleground.loot_drop_object.CurveControlPoint — DECLARES_METHOD → battleground.loot_drop_object.CurveControlPoint._asdict (Runtime class dictionary)
- battleground.loot_drop_object.CurveControlPoint — DECLARES_METHOD → battleground.loot_drop_object.CurveControlPoint._make (Runtime class dictionary)
- battleground.loot_drop_object.CurveControlPoint — DECLARES_METHOD → battleground.loot_drop_object.CurveControlPoint._replace (Runtime class dictionary)
- battleground.loot_drop_object.CurveControlPoint — DECLARES_PROPERTY → battleground.loot_drop_object.CurveControlPoint.direction (Runtime property descriptor)
- battleground.loot_drop_object.CurveControlPoint — DECLARES_PROPERTY → battleground.loot_drop_object.CurveControlPoint.position (Runtime property descriptor)
- battleground.loot_drop_object.CurveControlPoint — DECLARES_PROPERTY → battleground.loot_drop_object.CurveControlPoint.time (Runtime property descriptor)
- battleground.loot_drop_object.CurveControlPoint — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battleground.loot_drop_object.DescendSimulator — DECLARES_METHOD → battleground.loot_drop_object.DescendSimulator.tick (Runtime class dictionary)
- battleground.loot_drop_object.DescendSimulator — DECLARES_PROPERTY → battleground.loot_drop_object.DescendSimulator.matrix (Runtime property descriptor)
- battleground.loot_drop_object.DescendSimulator — INHERITS → components_base.component.Component (Runtime class __bases__)
- battleground.loot_drop_object.DropPlane — DECLARES_METHOD → battleground.loot_drop_object.DropPlane._DropPlane__closeCargo (Runtime class dictionary)
- battleground.loot_drop_object.DropPlane — DECLARES_METHOD → battleground.loot_drop_object.DropPlane._DropPlane__openCargo (Runtime class dictionary)
- battleground.loot_drop_object.DropPlane — DECLARES_METHOD → battleground.loot_drop_object.DropPlane.activate (Runtime class dictionary)
- battleground.loot_drop_object.DropPlane — DECLARES_METHOD → battleground.loot_drop_object.DropPlane.deactivate (Runtime class dictionary)
- battleground.loot_drop_object.DropPlane — DECLARES_METHOD → battleground.loot_drop_object.DropPlane.destroy (Runtime class dictionary)
- battleground.loot_drop_object.DropPlane — DECLARES_METHOD → battleground.loot_drop_object.DropPlane.tick (Runtime class dictionary)
- battleground.loot_drop_object.DropPlane — DECLARES_PROPERTY → battleground.loot_drop_object.DropPlane.flightYaw (Runtime property descriptor)
- battleground.loot_drop_object.DropPlane — INHERITS → components_base.component.Component (Runtime class __bases__)
- battleground.loot_drop_object.DropPlane — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.loot_drop_object.Easing — DECLARES_METHOD → battleground.loot_drop_object.Easing.exponentialEasing (Runtime class dictionary)
- battleground.loot_drop_object.Easing — DECLARES_METHOD → battleground.loot_drop_object.Easing.linearEasing (Runtime class dictionary)
- battleground.loot_drop_object.Easing — DECLARES_METHOD → battleground.loot_drop_object.Easing.reset (Runtime class dictionary)
- battleground.loot_drop_object.Easing — DECLARES_METHOD → battleground.loot_drop_object.Easing.squareEasing (Runtime class dictionary)
- battleground.loot_drop_object.Easing — DECLARES_METHOD → battleground.loot_drop_object.Easing.squareEasingInOut (Runtime class dictionary)
- battleground.loot_drop_object.Easing — DECLARES_METHOD → battleground.loot_drop_object.Easing.update (Runtime class dictionary)
- battleground.loot_drop_object.Easing — DECLARES_PROPERTY → battleground.loot_drop_object.Easing.a (Runtime property descriptor)
- battleground.loot_drop_object.Easing — DECLARES_PROPERTY → battleground.loot_drop_object.Easing.b (Runtime property descriptor)
- battleground.loot_drop_object.Easing — DECLARES_PROPERTY → battleground.loot_drop_object.Easing.stopped (Runtime property descriptor)
- battleground.loot_drop_object.Easing — DECLARES_PROPERTY → battleground.loot_drop_object.Easing.t (Runtime property descriptor)
- battleground.loot_drop_object.Easing — DECLARES_PROPERTY → battleground.loot_drop_object.Easing.value (Runtime property descriptor)
- battleground.loot_drop_object.Easing — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.loot_drop_object.Event — DECLARES_METHOD → battleground.loot_drop_object.Event.clear (Runtime class dictionary)
- battleground.loot_drop_object.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- battleground.loot_drop_object.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.loot_drop_object.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- battleground.loot_drop_object.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.loot_drop_object.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- battleground.loot_drop_object.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.loot_drop_object.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- battleground.loot_drop_object.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.loot_drop_object.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- battleground.loot_drop_object.IBattleDynamicObjectsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.exit (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.start (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.stop (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_drop_object.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.loot_drop_object.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.loot_drop_object.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.loot_drop_object.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.loot_drop_object.IBattleSessionProvider.invitations (Runtime property descriptor)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.loot_drop_object.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battleground.loot_drop_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.loot_drop_object.IBattleSessionProvider.shared (Runtime property descriptor)
- battleground.loot_drop_object.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.loot_drop_object.ISelfAssembler — DECLARES_METHOD → battleground.loot_drop_object.ISelfAssembler.assembleOnLoad (Runtime class dictionary)
- battleground.loot_drop_object.ISelfAssembler — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.loot_drop_object.Loader — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.loot_drop_object.ModelComponent — DECLARES_METHOD → battleground.loot_drop_object.ModelComponent.activate (Runtime class dictionary)
- battleground.loot_drop_object.ModelComponent — DECLARES_METHOD → battleground.loot_drop_object.ModelComponent.attach (Runtime class dictionary)
- battleground.loot_drop_object.ModelComponent — DECLARES_METHOD → battleground.loot_drop_object.ModelComponent.deactivate (Runtime class dictionary)
- battleground.loot_drop_object.ModelComponent — DECLARES_METHOD → battleground.loot_drop_object.ModelComponent.detach (Runtime class dictionary)
- battleground.loot_drop_object.ModelComponent — DECLARES_METHOD → battleground.loot_drop_object.ModelComponent.setMotor (Runtime class dictionary)
- battleground.loot_drop_object.ModelComponent — DECLARES_METHOD → battleground.loot_drop_object.ModelComponent.setPosition (Runtime class dictionary)
- battleground.loot_drop_object.ModelComponent — DECLARES_PROPERTY → battleground.loot_drop_object.ModelComponent.compoundModel (Runtime property descriptor)
- battleground.loot_drop_object.ModelComponent — DECLARES_PROPERTY → battleground.loot_drop_object.ModelComponent.position (Runtime property descriptor)
- battleground.loot_drop_object.ModelComponent — INHERITS → components_base.component.Component (Runtime class __bases__)
- battleground.loot_drop_object.ParachuteCargo — DECLARES_METHOD → battleground.loot_drop_object.ParachuteCargo._ParachuteCargo__animateLanding (Runtime class dictionary)
- battleground.loot_drop_object.ParachuteCargo — DECLARES_METHOD → battleground.loot_drop_object.ParachuteCargo.activate (Runtime class dictionary)
- battleground.loot_drop_object.ParachuteCargo — DECLARES_METHOD → battleground.loot_drop_object.ParachuteCargo.deactivate (Runtime class dictionary)
- battleground.loot_drop_object.ParachuteCargo — DECLARES_METHOD → battleground.loot_drop_object.ParachuteCargo.destroy (Runtime class dictionary)
- battleground.loot_drop_object.ParachuteCargo — DECLARES_METHOD → battleground.loot_drop_object.ParachuteCargo.tick (Runtime class dictionary)
- battleground.loot_drop_object.ParachuteCargo — INHERITS → components_base.component_controller.ComponentController (Runtime class __bases__)
- battleground.loot_drop_object.ParachuteCargo — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.loot_drop_object.PlaneLootAirdropSystem — DECLARES_METHOD → battleground.loot_drop_object.PlaneLootAirdropSystem.update (Runtime class dictionary)
- battleground.loot_drop_object.PlaneLootAirdropSystem — INHERITS → CGF.System (Runtime class __bases__)
- battleground.loot_drop_object.PlaneLootAirdrop — DECLARES_METHOD → battleground.loot_drop_object.PlaneLootAirdrop._PlaneLootAirdrop__dropCrate (Runtime class dictionary)
- battleground.loot_drop_object.PlaneLootAirdrop — DECLARES_METHOD → battleground.loot_drop_object.PlaneLootAirdrop._PlaneLootAirdrop__killCargo (Runtime class dictionary)
- battleground.loot_drop_object.PlaneLootAirdrop — DECLARES_METHOD → battleground.loot_drop_object.PlaneLootAirdrop._PlaneLootAirdrop__launchPlane (Runtime class dictionary)
- battleground.loot_drop_object.PlaneLootAirdrop — DECLARES_METHOD → battleground.loot_drop_object.PlaneLootAirdrop._PlaneLootAirdrop__onCargoLoad (Runtime class dictionary)
- battleground.loot_drop_object.PlaneLootAirdrop — DECLARES_METHOD → battleground.loot_drop_object.PlaneLootAirdrop._PlaneLootAirdrop__processFlightEnd (Runtime class dictionary)
- battleground.loot_drop_object.PlaneLootAirdrop — DECLARES_METHOD → battleground.loot_drop_object.PlaneLootAirdrop.destroy (Runtime class dictionary)
- battleground.loot_drop_object.PlaneLootAirdrop — DECLARES_METHOD → battleground.loot_drop_object.PlaneLootAirdrop.start (Runtime class dictionary)
- battleground.loot_drop_object.PlaneLootAirdrop — INHERITS → battleground.iself_assembler.ISelfAssembler (Runtime class __bases__)
- battleground.loot_drop_object.PlaneLootAirdrop — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.loot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.loot_drop_object.SequenceComponent._SequenceComponent__startUnchecked (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.loot_drop_object.SequenceComponent._SequenceComponent__stopUnchecked (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.loot_drop_object.SequenceComponent.bindAsTerrainEffect (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.loot_drop_object.SequenceComponent.bindToCompound (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.loot_drop_object.SequenceComponent.bindToModel (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.loot_drop_object.SequenceComponent.createTerrainEffect (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.loot_drop_object.SequenceComponent.deactivate (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.loot_drop_object.SequenceComponent.destroy (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.loot_drop_object.SequenceComponent.disable (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.loot_drop_object.SequenceComponent.enable (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.loot_drop_object.SequenceComponent.setTrigger (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.loot_drop_object.SequenceComponent.start (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.loot_drop_object.SequenceComponent.stop (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.loot_drop_object.SequenceComponent.unbind (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent — DECLARES_PROPERTY → battleground.loot_drop_object.SequenceComponent.sequenceAnimator (Runtime property descriptor)
- battleground.loot_drop_object.SequenceComponent — INHERITS → components_base.component.Component (Runtime class __bases__)
- battleground.loot_drop_object — IMPORTS → AnimationSequence (Runtime module namespace reference)
- battleground.loot_drop_object — IMPORTS → BigWorld (Runtime module namespace reference)
- battleground.loot_drop_object — IMPORTS → CGF (Runtime module namespace reference)
- battleground.loot_drop_object — IMPORTS → Math (Runtime module namespace reference)
- battleground.loot_drop_object — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battleground.loot_drop_object — IMPORTS → math (Runtime module namespace reference)
- battleground.loot_drop_object — IMPORTS → math_utils (Runtime module namespace reference)
- battleground.loot_drop_object — IMPORTS → random (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:41Z | runtime_introspection | Read-only REPL inventory: 161 symbols and 169 relationships.
