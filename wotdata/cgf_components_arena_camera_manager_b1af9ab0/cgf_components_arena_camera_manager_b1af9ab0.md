# cgf_components.arena_camera_manager runtime API

- Module: cgf_components.arena_camera_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:23Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### cgf_components.arena_camera_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ArenaCameraSystem", 
    "CGF", 
    "CameraComponent", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

### cgf_components.arena_camera_manager.ArenaCameraSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CameraActivated", 
    "CameraDeactivated", 
    "Reactions", 
    "getCameraTransform", 
    "onCameraAdded", 
    "onCameraRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.arena_camera_manager.ArenaCameraSystem.getCameraTransform

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.arena_camera_manager.ArenaCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/arena_camera_manager.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.arena_camera_manager.ArenaCameraSystem.onCameraAdded

- Kind: method
- Signature: (self, cameraComponent, transformComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.arena_camera_manager.ArenaCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cameraComponent", 
      "transformComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/arena_camera_manager.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.arena_camera_manager.ArenaCameraSystem.onCameraRemoved

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.arena_camera_manager.ArenaCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/arena_camera_manager.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.arena_camera_manager.ArenaCameraSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.arena_camera_manager.ArenaCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/arena_camera_manager.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.arena_camera_manager.CameraComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fluency", 
    "name", 
    "rotationSensitivity", 
    "zoomSensitivity"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.arena_camera_manager.CameraComponent.fluency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.arena_camera_manager.CameraComponent"
}

### cgf_components.arena_camera_manager.CameraComponent.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.arena_camera_manager.CameraComponent"
}

### cgf_components.arena_camera_manager.CameraComponent.rotationSensitivity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.arena_camera_manager.CameraComponent"
}

### cgf_components.arena_camera_manager.CameraComponent.zoomSensitivity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.arena_camera_manager.CameraComponent"
}

### cgf_components.arena_camera_manager._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_components.arena_camera_manager.ArenaCameraSystem — DECLARES_METHOD → cgf_components.arena_camera_manager.ArenaCameraSystem.getCameraTransform (Runtime class dictionary)
- cgf_components.arena_camera_manager.ArenaCameraSystem — DECLARES_METHOD → cgf_components.arena_camera_manager.ArenaCameraSystem.onCameraAdded (Runtime class dictionary)
- cgf_components.arena_camera_manager.ArenaCameraSystem — DECLARES_METHOD → cgf_components.arena_camera_manager.ArenaCameraSystem.onCameraRemoved (Runtime class dictionary)
- cgf_components.arena_camera_manager.ArenaCameraSystem — DECLARES_METHOD → cgf_components.arena_camera_manager.ArenaCameraSystem.update (Runtime class dictionary)
- cgf_components.arena_camera_manager.ArenaCameraSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.arena_camera_manager.CameraComponent — DECLARES_PROPERTY → cgf_components.arena_camera_manager.CameraComponent.fluency (Runtime property descriptor)
- cgf_components.arena_camera_manager.CameraComponent — DECLARES_PROPERTY → cgf_components.arena_camera_manager.CameraComponent.name (Runtime property descriptor)
- cgf_components.arena_camera_manager.CameraComponent — DECLARES_PROPERTY → cgf_components.arena_camera_manager.CameraComponent.rotationSensitivity (Runtime property descriptor)
- cgf_components.arena_camera_manager.CameraComponent — DECLARES_PROPERTY → cgf_components.arena_camera_manager.CameraComponent.zoomSensitivity (Runtime property descriptor)
- cgf_components.arena_camera_manager.CameraComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.arena_camera_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components.arena_camera_manager — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.arena_camera_manager — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:23Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 13 relationships.
