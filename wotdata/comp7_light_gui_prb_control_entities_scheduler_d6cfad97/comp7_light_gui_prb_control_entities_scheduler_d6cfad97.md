# comp7_light.gui.prb_control.entities.scheduler runtime API

- Module: comp7_light.gui.prb_control.entities.scheduler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:24Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### comp7_light.gui.prb_control.entities.scheduler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseScheduler", 
    "BigWorld", 
    "Comp7LightScheduler", 
    "IComp7LightController", 
    "LeavePrbAction", 
    "PrimeTimeStatus", 
    "R", 
    "SystemMessages", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "g_eventDispatcher", 
    "prbDispatcherProperty"
  ]
}

### comp7_light.gui.prb_control.entities.scheduler.BaseScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### comp7_light.gui.prb_control.entities.scheduler.BaseScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.BaseScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/scheduler.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.BaseScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.BaseScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/scheduler.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Comp7LightScheduler__checkLeave", 
    "_Comp7LightScheduler__comp7LightController", 
    "_Comp7LightScheduler__doLeave", 
    "_Comp7LightScheduler__update", 
    "fini", 
    "init", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

### comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler._Comp7LightScheduler__checkLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/scheduler.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler._Comp7LightScheduler__doLeave

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler._Comp7LightScheduler__update

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/scheduler.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/scheduler.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/scheduler.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler"
}

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.LeavePrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ignoreConfirmation", 
    "isExit", 
    "parent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.prb_control.entities.scheduler.PrimeTimeStatus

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

### comp7_light.gui.prb_control.entities.scheduler.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.scheduler.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### comp7_light.gui.prb_control.entities.scheduler.prbDispatcherProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.prb_control.entities.scheduler.BaseScheduler — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.BaseScheduler.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.BaseScheduler — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.BaseScheduler.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.BaseScheduler — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler._Comp7LightScheduler__checkLeave (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler._Comp7LightScheduler__doLeave (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler._Comp7LightScheduler__update (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler.prbDispatcher (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler — INHERITS → gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.scheduler.LeavePrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.scheduler.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.scheduler.prbDispatcherProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.scheduler — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- comp7_light.gui.prb_control.entities.scheduler — IMPORTS → BigWorld (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.scheduler — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.scheduler — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.scheduler — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:24Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 40 relationships.
