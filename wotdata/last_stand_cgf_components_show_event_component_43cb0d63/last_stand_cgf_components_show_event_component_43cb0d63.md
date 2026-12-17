# last_stand.cgf_components.show_event_component runtime API

- Module: last_stand.cgf_components.show_event_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:59:02Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### last_stand.cgf_components.show_event_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CGF", 
    "DynamicModelComponent", 
    "IGlobalListener", 
    "IHangarLoadingController", 
    "ILSController", 
    "ILSSoundController", 
    "LSShowEventComponent", 
    "LSShowEventRewardComponent", 
    "LSShowEventSystem", 
    "SelectionComponent", 
    "absolute_import", 
    "dependency", 
    "registerComponent"
  ]
}

### last_stand.cgf_components.show_event_component.DynamicModelComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "attachToCompound", 
    "detachFromCompound", 
    "getModelName", 
    "getRootSuperModel", 
    "setMaterialDiffuseMap", 
    "setMaterialParameterFloat", 
    "setMaterialParameterVector2", 
    "setMaterialParameterVector3", 
    "setMaterialParameterVector4", 
    "setOverlayEnabled"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### last_stand.cgf_components.show_event_component.DynamicModelComponent.attachToCompound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

attachToCompound(self: GenericComponents.DynamicModelComponent, arg0: BigWorld.PyAttachment) -> None


Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "attachToCompound(self: GenericComponents.DynamicModelComponent, arg0: BigWorld.PyAttachment) -> None\n", 
    "kind": "native_callable"
  }
}

### last_stand.cgf_components.show_event_component.DynamicModelComponent.detachFromCompound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

detachFromCompound(self: GenericComponents.DynamicModelComponent, arg0: BigWorld.PyAttachment) -> None


Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "detachFromCompound(self: GenericComponents.DynamicModelComponent, arg0: BigWorld.PyAttachment) -> None\n", 
    "kind": "native_callable"
  }
}

### last_stand.cgf_components.show_event_component.DynamicModelComponent.getModelName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getModelName(self: GenericComponents.DynamicModelComponent) -> unicode


Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getModelName(self: GenericComponents.DynamicModelComponent) -> unicode\n", 
    "kind": "native_callable"
  }
}

### last_stand.cgf_components.show_event_component.DynamicModelComponent.getRootSuperModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getRootSuperModel(self: GenericComponents.DynamicModelComponent) -> 


Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getRootSuperModel(self: GenericComponents.DynamicModelComponent) -> \n", 
    "kind": "native_callable"
  }
}

### last_stand.cgf_components.show_event_component.DynamicModelComponent.setMaterialDiffuseMap

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMaterialDiffuseMap(self: GenericComponents.DynamicModelComponent, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMaterialDiffuseMap(self: GenericComponents.DynamicModelComponent, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### last_stand.cgf_components.show_event_component.DynamicModelComponent.setMaterialParameterFloat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMaterialParameterFloat(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: float) -> bool


Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMaterialParameterFloat(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: float) -> bool\n", 
    "kind": "native_callable"
  }
}

### last_stand.cgf_components.show_event_component.DynamicModelComponent.setMaterialParameterVector2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMaterialParameterVector2(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMaterialParameterVector2(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector2) -> bool\n", 
    "kind": "native_callable"
  }
}

### last_stand.cgf_components.show_event_component.DynamicModelComponent.setMaterialParameterVector3

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMaterialParameterVector3(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMaterialParameterVector3(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### last_stand.cgf_components.show_event_component.DynamicModelComponent.setMaterialParameterVector4

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMaterialParameterVector4(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector4) -> bool


Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMaterialParameterVector4(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector4) -> bool\n", 
    "kind": "native_callable"
  }
}

### last_stand.cgf_components.show_event_component.DynamicModelComponent.setOverlayEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setOverlayEnabled(self: GenericComponents.DynamicModelComponent, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setOverlayEnabled(self: GenericComponents.DynamicModelComponent, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### last_stand.cgf_components.show_event_component.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### last_stand.cgf_components.show_event_component.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.IHangarLoadingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isHangarLoadedAfterLogin", 
    "onHangarLoadedAfterLogin"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.cgf_components.show_event_component.IHangarLoadingController.isHangarLoadedAfterLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.IHangarLoadingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.cgf_components.show_event_component.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController"
}

### last_stand.cgf_components.show_event_component.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.cgf_components.show_event_component.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.ILSSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "playSoundEvent"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.cgf_components.show_event_component.ILSSoundController.playSoundEvent

- Kind: method
- Signature: (self, audioEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSSoundController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "audioEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_sound_controller.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.LSShowEventComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "lsCtrl", 
    "lsSoundCtrl", 
    "showEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.cgf_components.show_event_component.LSShowEventComponent.showEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/cgf_components/show_event_component.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.LSShowEventRewardComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.cgf_components.show_event_component.LSShowEventSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "Reactions", 
    "SelectionAccess", 
    "SelectionActivated", 
    "SelectionDeactivated", 
    "ShowEventActivated", 
    "ShowEventIterate", 
    "ShowEventModelsActivated", 
    "ShowEventRewardActivated", 
    "_onSettingsUpdate", 
    "_updateGameObjectComponent", 
    "_updateVisibility", 
    "hangarLoadingController", 
    "lsCtrl", 
    "onAddedRewardComponent", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onPrbEntitySwitched", 
    "onSelectionAdded", 
    "onSelectionRemoved", 
    "onShowEventAdded", 
    "update"
  ], 
  "bases": [
    "CGF.System", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### last_stand.cgf_components.show_event_component.LSShowEventSystem._onSettingsUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/cgf_components/show_event_component.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.LSShowEventSystem._updateGameObjectComponent

- Kind: method
- Signature: (self, eventGameObject, queue, selectionAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventGameObject", 
      "queue", 
      "selectionAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/cgf_components/show_event_component.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.LSShowEventSystem._updateVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/cgf_components/show_event_component.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.LSShowEventSystem.onAddedRewardComponent

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/cgf_components/show_event_component.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.LSShowEventSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/cgf_components/show_event_component.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.LSShowEventSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/cgf_components/show_event_component.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.LSShowEventSystem.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/cgf_components/show_event_component.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.LSShowEventSystem.onSelectionAdded

- Kind: method
- Signature: (self, showEventComponent, selectionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "showEventComponent", 
      "selectionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/cgf_components/show_event_component.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.LSShowEventSystem.onSelectionRemoved

- Kind: method
- Signature: (self, showEventComponent, selectionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "showEventComponent", 
      "selectionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/cgf_components/show_event_component.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.LSShowEventSystem.onShowEventAdded

- Kind: method
- Signature: (self, go, q, selectionAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "go", 
      "q", 
      "selectionAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/cgf_components/show_event_component.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.LSShowEventSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/cgf_components/show_event_component.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.cgf_components.show_event_component.SelectionComponent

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

### last_stand.cgf_components.show_event_component.registerComponent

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

- last_stand.cgf_components.show_event_component.DynamicModelComponent — DECLARES_METHOD → last_stand.cgf_components.show_event_component.DynamicModelComponent.attachToCompound (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.DynamicModelComponent — DECLARES_METHOD → last_stand.cgf_components.show_event_component.DynamicModelComponent.detachFromCompound (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.DynamicModelComponent — DECLARES_METHOD → last_stand.cgf_components.show_event_component.DynamicModelComponent.getModelName (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.DynamicModelComponent — DECLARES_METHOD → last_stand.cgf_components.show_event_component.DynamicModelComponent.getRootSuperModel (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.DynamicModelComponent — DECLARES_METHOD → last_stand.cgf_components.show_event_component.DynamicModelComponent.setMaterialDiffuseMap (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.DynamicModelComponent — DECLARES_METHOD → last_stand.cgf_components.show_event_component.DynamicModelComponent.setMaterialParameterFloat (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.DynamicModelComponent — DECLARES_METHOD → last_stand.cgf_components.show_event_component.DynamicModelComponent.setMaterialParameterVector2 (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.DynamicModelComponent — DECLARES_METHOD → last_stand.cgf_components.show_event_component.DynamicModelComponent.setMaterialParameterVector3 (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.DynamicModelComponent — DECLARES_METHOD → last_stand.cgf_components.show_event_component.DynamicModelComponent.setMaterialParameterVector4 (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.DynamicModelComponent — DECLARES_METHOD → last_stand.cgf_components.show_event_component.DynamicModelComponent.setOverlayEnabled (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.DynamicModelComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.IGlobalListener — DECLARES_METHOD → last_stand.cgf_components.show_event_component.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.IGlobalListener — DECLARES_METHOD → last_stand.cgf_components.show_event_component.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.IGlobalListener — DECLARES_METHOD → last_stand.cgf_components.show_event_component.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.IGlobalListener — DECLARES_METHOD → last_stand.cgf_components.show_event_component.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.IHangarLoadingController — DECLARES_METHOD → last_stand.cgf_components.show_event_component.IHangarLoadingController.isHangarLoadedAfterLogin (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.IHangarLoadingController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.ILSController — DECLARES_METHOD → last_stand.cgf_components.show_event_component.ILSController.getConfig (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController — DECLARES_METHOD → last_stand.cgf_components.show_event_component.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController — DECLARES_METHOD → last_stand.cgf_components.show_event_component.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController — DECLARES_METHOD → last_stand.cgf_components.show_event_component.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController — DECLARES_METHOD → last_stand.cgf_components.show_event_component.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController — DECLARES_METHOD → last_stand.cgf_components.show_event_component.ILSController.isAvailable (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController — DECLARES_METHOD → last_stand.cgf_components.show_event_component.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController — DECLARES_METHOD → last_stand.cgf_components.show_event_component.ILSController.isEnabled (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController — DECLARES_METHOD → last_stand.cgf_components.show_event_component.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController — DECLARES_METHOD → last_stand.cgf_components.show_event_component.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController — DECLARES_METHOD → last_stand.cgf_components.show_event_component.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController — DECLARES_METHOD → last_stand.cgf_components.show_event_component.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController — DECLARES_METHOD → last_stand.cgf_components.show_event_component.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController — DECLARES_METHOD → last_stand.cgf_components.show_event_component.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController — DECLARES_METHOD → last_stand.cgf_components.show_event_component.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController — DECLARES_METHOD → last_stand.cgf_components.show_event_component.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController — DECLARES_METHOD → last_stand.cgf_components.show_event_component.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController — DECLARES_METHOD → last_stand.cgf_components.show_event_component.ILSController.openHangar (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController — DECLARES_METHOD → last_stand.cgf_components.show_event_component.ILSController.selectBattle (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController — DECLARES_METHOD → last_stand.cgf_components.show_event_component.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController — DECLARES_PROPERTY → last_stand.cgf_components.show_event_component.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.cgf_components.show_event_component.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.ILSSoundController — DECLARES_METHOD → last_stand.cgf_components.show_event_component.ILSSoundController.playSoundEvent (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSSoundController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.LSShowEventComponent — DECLARES_METHOD → last_stand.cgf_components.show_event_component.LSShowEventComponent.showEvent (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.LSShowEventRewardComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.LSShowEventSystem — DECLARES_METHOD → last_stand.cgf_components.show_event_component.LSShowEventSystem._onSettingsUpdate (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventSystem — DECLARES_METHOD → last_stand.cgf_components.show_event_component.LSShowEventSystem._updateGameObjectComponent (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventSystem — DECLARES_METHOD → last_stand.cgf_components.show_event_component.LSShowEventSystem._updateVisibility (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventSystem — DECLARES_METHOD → last_stand.cgf_components.show_event_component.LSShowEventSystem.onAddedRewardComponent (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventSystem — DECLARES_METHOD → last_stand.cgf_components.show_event_component.LSShowEventSystem.onMappingLoaded (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventSystem — DECLARES_METHOD → last_stand.cgf_components.show_event_component.LSShowEventSystem.onMappingUnloaded (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventSystem — DECLARES_METHOD → last_stand.cgf_components.show_event_component.LSShowEventSystem.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventSystem — DECLARES_METHOD → last_stand.cgf_components.show_event_component.LSShowEventSystem.onSelectionAdded (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventSystem — DECLARES_METHOD → last_stand.cgf_components.show_event_component.LSShowEventSystem.onSelectionRemoved (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventSystem — DECLARES_METHOD → last_stand.cgf_components.show_event_component.LSShowEventSystem.onShowEventAdded (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventSystem — DECLARES_METHOD → last_stand.cgf_components.show_event_component.LSShowEventSystem.update (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventSystem — INHERITS → CGF.System (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.LSShowEventSystem — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.SelectionComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.cgf_components.show_event_component — IMPORTS → CGF (Runtime module namespace reference)
- last_stand.cgf_components.show_event_component — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:59:02Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 65 relationships.
