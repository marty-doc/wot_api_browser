# Input runtime API

- Module: Input
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:37Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### Input

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "AxisInputAction", 
    "InputAction", 
    "InputLayer", 
    "InputSystem", 
    "InputTrigger", 
    "InputTriggerContinuous", 
    "InputTriggerDown", 
    "InputTriggerHold", 
    "InputTriggerHoldAndRelease", 
    "InputTriggerPressed", 
    "InputTriggerPulse", 
    "InputTriggerReleased", 
    "InputTriggerTap", 
    "KeyInputAction", 
    "LANGUAGE_CHS", 
    "LANGUAGE_CHT", 
    "LANGUAGE_JAPANESE", 
    "LANGUAGE_KOREAN", 
    "LANGUAGE_NON_IME", 
    "Language", 
    "MouseInputAction", 
    "STATE_ENGLISH", 
    "STATE_OFF", 
    "STATE_ON", 
    "State", 
    "TriggerEvent", 
    "inputSystem", 
    "isActive", 
    "isFired", 
    "loadProfiles", 
    "setCommandMapping", 
    "setCommandMappingNames", 
    "unloadProfiles"
  ]
}

### Input.AxisInputAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "bindReaction", 
    "setPredicate", 
    "unbindReaction"
  ], 
  "bases": [
    "Input.InputAction"
  ]
}

### Input.AxisInputAction.bindReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

bindReaction(self: Input.AxisInputAction, reaction: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "Input.AxisInputAction", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "bindReaction(self: Input.AxisInputAction, reaction: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### Input.AxisInputAction.setPredicate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPredicate(self: Input.AxisInputAction, predicate: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "Input.AxisInputAction", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPredicate(self: Input.AxisInputAction, predicate: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### Input.AxisInputAction.unbindReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

unbindReaction(self: Input.AxisInputAction) -> None


Attributes JSON:
{
  "owner_class": "Input.AxisInputAction", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "unbindReaction(self: Input.AxisInputAction) -> None\n", 
    "kind": "native_callable"
  }
}

### Input.InputAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Input.InputLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  AVATAR_INPUT_LAYER

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AVATAR_INPUT_LAYER", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Input.InputLayer.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Input.InputLayer"
}

### Input.InputSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "activateProfile", 
    "addProfile", 
    "deactivateProfile", 
    "findAction", 
    "getProfileNames", 
    "getProfilePriority", 
    "handleAxisEventForLayer", 
    "handleKeyEventForLayer", 
    "handleMouseEventForLayer", 
    "hasProfile", 
    "isActiveProfile", 
    "removeAllProfiles", 
    "removeProfile", 
    "reset", 
    "resetForLayer"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Input.InputSystem.activateProfile

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

activateProfile(self: Input.InputSystem, profileName: unicode) -> bool


Attributes JSON:
{
  "owner_class": "Input.InputSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "activateProfile(self: Input.InputSystem, profileName: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### Input.InputSystem.addProfile

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addProfile(self: Input.InputSystem, profileName: unicode, layer: int, actions: List[Input.InputAction], activate: bool = False, priority: Optional[int] = None) -> bool


Attributes JSON:
{
  "owner_class": "Input.InputSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addProfile(self: Input.InputSystem, profileName: unicode, layer: int, actions: List[Input.InputAction], activate: bool = False, priority: Optional[int] = None) -> bool\n", 
    "kind": "native_callable"
  }
}

### Input.InputSystem.deactivateProfile

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

deactivateProfile(self: Input.InputSystem, profileName: unicode, unbindAllReactions: bool = False) -> bool


Attributes JSON:
{
  "owner_class": "Input.InputSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "deactivateProfile(self: Input.InputSystem, profileName: unicode, unbindAllReactions: bool = False) -> bool\n", 
    "kind": "native_callable"
  }
}

### Input.InputSystem.findAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

findAction(self: Input.InputSystem, profileName: unicode, actionName: unicode) -> Input.InputAction


Attributes JSON:
{
  "owner_class": "Input.InputSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "findAction(self: Input.InputSystem, profileName: unicode, actionName: unicode) -> Input.InputAction\n", 
    "kind": "native_callable"
  }
}

### Input.InputSystem.getProfileNames

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getProfileNames(self: Input.InputSystem, activeOnly: bool = True, layer: Optional[int] = None) -> List[unicode]


Attributes JSON:
{
  "owner_class": "Input.InputSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getProfileNames(self: Input.InputSystem, activeOnly: bool = True, layer: Optional[int] = None) -> List[unicode]\n", 
    "kind": "native_callable"
  }
}

### Input.InputSystem.getProfilePriority

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getProfilePriority(self: Input.InputSystem, profileName: unicode) -> Optional[int]


Attributes JSON:
{
  "owner_class": "Input.InputSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getProfilePriority(self: Input.InputSystem, profileName: unicode) -> Optional[int]\n", 
    "kind": "native_callable"
  }
}

### Input.InputSystem.handleAxisEventForLayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleAxisEventForLayer(self: Input.InputSystem, layer: int, axisEvent: BW::PyAxisEvent) -> bool


Attributes JSON:
{
  "owner_class": "Input.InputSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "handleAxisEventForLayer(self: Input.InputSystem, layer: int, axisEvent: BW::PyAxisEvent) -> bool\n", 
    "kind": "native_callable"
  }
}

### Input.InputSystem.handleKeyEventForLayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleKeyEventForLayer(self: Input.InputSystem, layer: int, keyEvent: BW::PyKeyEvent) -> bool


Attributes JSON:
{
  "owner_class": "Input.InputSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "handleKeyEventForLayer(self: Input.InputSystem, layer: int, keyEvent: BW::PyKeyEvent) -> bool\n", 
    "kind": "native_callable"
  }
}

### Input.InputSystem.handleMouseEventForLayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMouseEventForLayer(self: Input.InputSystem, layer: int, mouseEvent: BW::PyMouseEvent) -> bool


Attributes JSON:
{
  "owner_class": "Input.InputSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "handleMouseEventForLayer(self: Input.InputSystem, layer: int, mouseEvent: BW::PyMouseEvent) -> bool\n", 
    "kind": "native_callable"
  }
}

### Input.InputSystem.hasProfile

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

hasProfile(self: Input.InputSystem, profileName: unicode) -> bool


Attributes JSON:
{
  "owner_class": "Input.InputSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "hasProfile(self: Input.InputSystem, profileName: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### Input.InputSystem.isActiveProfile

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isActiveProfile(self: Input.InputSystem, profileName: unicode) -> bool


Attributes JSON:
{
  "owner_class": "Input.InputSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isActiveProfile(self: Input.InputSystem, profileName: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### Input.InputSystem.removeAllProfiles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeAllProfiles(self: Input.InputSystem) -> None


Attributes JSON:
{
  "owner_class": "Input.InputSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeAllProfiles(self: Input.InputSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### Input.InputSystem.removeProfile

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeProfile(self: Input.InputSystem, profileName: unicode) -> bool


Attributes JSON:
{
  "owner_class": "Input.InputSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeProfile(self: Input.InputSystem, profileName: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### Input.InputSystem.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reset(self: Input.InputSystem) -> None


Attributes JSON:
{
  "owner_class": "Input.InputSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reset(self: Input.InputSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### Input.InputSystem.resetForLayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

resetForLayer(self: Input.InputSystem, layer: int) -> None


Attributes JSON:
{
  "owner_class": "Input.InputSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "resetForLayer(self: Input.InputSystem, layer: int) -> None\n", 
    "kind": "native_callable"
  }
}

### Input.InputTrigger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Input.InputTriggerContinuous

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Input.InputTrigger"
  ]
}

### Input.InputTriggerDown

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Input.InputTriggerContinuous"
  ]
}

### Input.InputTriggerHold

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Input.InputTriggerContinuous"
  ]
}

### Input.InputTriggerHoldAndRelease

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Input.InputTriggerContinuous"
  ]
}

### Input.InputTriggerPressed

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Input.InputTrigger"
  ]
}

### Input.InputTriggerPulse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Input.InputTriggerContinuous"
  ]
}

### Input.InputTriggerReleased

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Input.InputTrigger"
  ]
}

### Input.InputTriggerTap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Input.InputTriggerContinuous"
  ]
}

### Input.KeyInputAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "bindEventReaction", 
    "setPredicate", 
    "unbindEventReaction"
  ], 
  "bases": [
    "Input.InputAction"
  ]
}

### Input.KeyInputAction.bindEventReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

bindEventReaction(self: Input.KeyInputAction, triggerEvent: Input.TriggerEvent, reaction: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "Input.KeyInputAction", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "bindEventReaction(self: Input.KeyInputAction, triggerEvent: Input.TriggerEvent, reaction: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### Input.KeyInputAction.setPredicate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPredicate(self: Input.KeyInputAction, predicate: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "Input.KeyInputAction", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPredicate(self: Input.KeyInputAction, predicate: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### Input.KeyInputAction.unbindEventReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

unbindEventReaction(self: Input.KeyInputAction, triggerEvent: Input.TriggerEvent) -> None


Attributes JSON:
{
  "owner_class": "Input.KeyInputAction", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "unbindEventReaction(self: Input.KeyInputAction, triggerEvent: Input.TriggerEvent) -> None\n", 
    "kind": "native_callable"
  }
}

### Input.Language

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  LANGUAGE_CHT

  LANGUAGE_CHS

  LANGUAGE_NON_IME

  LANGUAGE_KOREAN

  LANGUAGE_JAPANESE

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LANGUAGE_CHS", 
    "LANGUAGE_CHT", 
    "LANGUAGE_JAPANESE", 
    "LANGUAGE_KOREAN", 
    "LANGUAGE_NON_IME", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Input.Language.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Input.Language"
}

### Input.MouseInputAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "bindReaction", 
    "setPredicate", 
    "unbindReaction"
  ], 
  "bases": [
    "Input.InputAction"
  ]
}

### Input.MouseInputAction.bindReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

bindReaction(self: Input.MouseInputAction, reaction: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "Input.MouseInputAction", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "bindReaction(self: Input.MouseInputAction, reaction: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### Input.MouseInputAction.setPredicate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPredicate(self: Input.MouseInputAction, predicate: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "Input.MouseInputAction", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPredicate(self: Input.MouseInputAction, predicate: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### Input.MouseInputAction.unbindReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

unbindReaction(self: Input.MouseInputAction) -> None


Attributes JSON:
{
  "owner_class": "Input.MouseInputAction", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "unbindReaction(self: Input.MouseInputAction) -> None\n", 
    "kind": "native_callable"
  }
}

### Input.State

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  STATE_OFF

  STATE_ON

  STATE_ENGLISH

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "STATE_ENGLISH", 
    "STATE_OFF", 
    "STATE_ON", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Input.State.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Input.State"
}

### Input.TriggerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  Started

  Canceled

  Completed

  OnProcess

  Triggered

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Canceled", 
    "Completed", 
    "OnProcess", 
    "Started", 
    "Triggered", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Input.TriggerEvent.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Input.TriggerEvent"
}

### Input.inputSystem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

inputSystem() -> Input.InputSystem


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "inputSystem() -> Input.InputSystem\n", 
    "kind": "native_callable"
  }
}

### Input.isActive

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isActive(command: int) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isActive(command: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### Input.isFired

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isFired(command: int, key: int) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isFired(command: int, key: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### Input.loadProfiles

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

loadProfiles(fileName: Optional[unicode] = None) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "loadProfiles(fileName: Optional[unicode] = None) -> bool\n", 
    "kind": "native_callable"
  }
}

### Input.setCommandMapping

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setCommandMapping(mapping: BW::ScriptObject) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setCommandMapping(mapping: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### Input.setCommandMappingNames

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setCommandMappingNames(commands: Dict[int, unicode]) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setCommandMappingNames(commands: Dict[int, unicode]) -> None\n", 
    "kind": "native_callable"
  }
}

### Input.unloadProfiles

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

unloadProfiles() -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "unloadProfiles() -> None\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Input.AxisInputAction — DECLARES_METHOD → Input.AxisInputAction.bindReaction (Runtime class dictionary)
- Input.AxisInputAction — DECLARES_METHOD → Input.AxisInputAction.setPredicate (Runtime class dictionary)
- Input.AxisInputAction — DECLARES_METHOD → Input.AxisInputAction.unbindReaction (Runtime class dictionary)
- Input.AxisInputAction — INHERITS → Input.InputAction (Runtime class __bases__)
- Input.InputAction — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Input.InputLayer — DECLARES_PROPERTY → Input.InputLayer.name (Runtime property descriptor)
- Input.InputLayer — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Input.InputSystem — DECLARES_METHOD → Input.InputSystem.activateProfile (Runtime class dictionary)
- Input.InputSystem — DECLARES_METHOD → Input.InputSystem.addProfile (Runtime class dictionary)
- Input.InputSystem — DECLARES_METHOD → Input.InputSystem.deactivateProfile (Runtime class dictionary)
- Input.InputSystem — DECLARES_METHOD → Input.InputSystem.findAction (Runtime class dictionary)
- Input.InputSystem — DECLARES_METHOD → Input.InputSystem.getProfileNames (Runtime class dictionary)
- Input.InputSystem — DECLARES_METHOD → Input.InputSystem.getProfilePriority (Runtime class dictionary)
- Input.InputSystem — DECLARES_METHOD → Input.InputSystem.handleAxisEventForLayer (Runtime class dictionary)
- Input.InputSystem — DECLARES_METHOD → Input.InputSystem.handleKeyEventForLayer (Runtime class dictionary)
- Input.InputSystem — DECLARES_METHOD → Input.InputSystem.handleMouseEventForLayer (Runtime class dictionary)
- Input.InputSystem — DECLARES_METHOD → Input.InputSystem.hasProfile (Runtime class dictionary)
- Input.InputSystem — DECLARES_METHOD → Input.InputSystem.isActiveProfile (Runtime class dictionary)
- Input.InputSystem — DECLARES_METHOD → Input.InputSystem.removeAllProfiles (Runtime class dictionary)
- Input.InputSystem — DECLARES_METHOD → Input.InputSystem.removeProfile (Runtime class dictionary)
- Input.InputSystem — DECLARES_METHOD → Input.InputSystem.reset (Runtime class dictionary)
- Input.InputSystem — DECLARES_METHOD → Input.InputSystem.resetForLayer (Runtime class dictionary)
- Input.InputSystem — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Input.InputTriggerContinuous — INHERITS → Input.InputTrigger (Runtime class __bases__)
- Input.InputTriggerDown — INHERITS → Input.InputTriggerContinuous (Runtime class __bases__)
- Input.InputTriggerHoldAndRelease — INHERITS → Input.InputTriggerContinuous (Runtime class __bases__)
- Input.InputTriggerHold — INHERITS → Input.InputTriggerContinuous (Runtime class __bases__)
- Input.InputTriggerPressed — INHERITS → Input.InputTrigger (Runtime class __bases__)
- Input.InputTriggerPulse — INHERITS → Input.InputTriggerContinuous (Runtime class __bases__)
- Input.InputTriggerReleased — INHERITS → Input.InputTrigger (Runtime class __bases__)
- Input.InputTriggerTap — INHERITS → Input.InputTriggerContinuous (Runtime class __bases__)
- Input.InputTrigger — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Input.KeyInputAction — DECLARES_METHOD → Input.KeyInputAction.bindEventReaction (Runtime class dictionary)
- Input.KeyInputAction — DECLARES_METHOD → Input.KeyInputAction.setPredicate (Runtime class dictionary)
- Input.KeyInputAction — DECLARES_METHOD → Input.KeyInputAction.unbindEventReaction (Runtime class dictionary)
- Input.KeyInputAction — INHERITS → Input.InputAction (Runtime class __bases__)
- Input.Language — DECLARES_PROPERTY → Input.Language.name (Runtime property descriptor)
- Input.Language — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Input.MouseInputAction — DECLARES_METHOD → Input.MouseInputAction.bindReaction (Runtime class dictionary)
- Input.MouseInputAction — DECLARES_METHOD → Input.MouseInputAction.setPredicate (Runtime class dictionary)
- Input.MouseInputAction — DECLARES_METHOD → Input.MouseInputAction.unbindReaction (Runtime class dictionary)
- Input.MouseInputAction — INHERITS → Input.InputAction (Runtime class __bases__)
- Input.State — DECLARES_PROPERTY → Input.State.name (Runtime property descriptor)
- Input.State — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Input.TriggerEvent — DECLARES_PROPERTY → Input.TriggerEvent.name (Runtime property descriptor)
- Input.TriggerEvent — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:37Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 46 relationships.
