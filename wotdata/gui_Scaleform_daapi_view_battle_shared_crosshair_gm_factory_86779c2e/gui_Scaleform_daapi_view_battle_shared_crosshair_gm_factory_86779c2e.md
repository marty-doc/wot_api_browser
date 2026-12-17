# gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:49Z
- Symbols: 142
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BattleReplay", 
    "DefaultGunMarkerComponent", 
    "GUN_MARKER_TYPE", 
    "GunMarkerComponent", 
    "GunMarkersComponents", 
    "GunMarkersSetInfo", 
    "SPGGunMarkerComponent", 
    "Type", 
    "VehicleArenaInfoVO", 
    "VehicleMechanicKeys", 
    "VideoGunMarkerComponent", 
    "_CONSTANTS", 
    "_ControlMarkersFactory", 
    "_DevControlMarkersFactory", 
    "_EquipmentMarkersFactory", 
    "_FACTORIES_COLLECTION", 
    "_GUN_MARKER_LINKAGES", 
    "_GunMarkersFactories", 
    "_GunMarkersFactory", 
    "_OptionalMarkersFactory", 
    "_VIEW_ID", 
    "absolute_import", 
    "createComponents", 
    "overrideComponents", 
    "useDefaultGunMarkers"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.DefaultGunMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_createView"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.DefaultGunMarkerComponent._createView

- Kind: method
- Signature: (self, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.DefaultGunMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GUN_MARKER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CLIENT", 
    "DUAL_ACC", 
    "SERVER", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_clearDataProvider", 
    "_createView", 
    "_setupDataProvider", 
    "addView", 
    "destroy", 
    "getMarkerType", 
    "getName", 
    "getScale", 
    "getViewID", 
    "getViewSettings", 
    "isActive", 
    "removeView", 
    "setActive", 
    "setDataProvider", 
    "setScale"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent._clearDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent._createView

- Kind: method
- Signature: (self, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent._setupDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.addView

- Kind: method
- Signature: (self, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.getMarkerType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.getScale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.getViewID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.getViewSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.removeView

- Kind: method
- Signature: (self, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.setActive

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "active"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.setDataProvider

- Kind: method
- Signature: (self, markerType, dataProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerType", 
      "dataProvider"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.setScale

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addView", 
    "clear", 
    "getComponentByName", 
    "getComponentByType", 
    "getComponentsNumber", 
    "getViewSettings", 
    "popComponent", 
    "removeView", 
    "setScale", 
    "switch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.addView

- Kind: method
- Signature: (self, container, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "container", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.getComponentByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.getComponentByType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerType", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.getComponentsNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.getViewSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.popComponent

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.removeView

- Kind: method
- Signature: (self, container, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "container", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.setScale

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.switch

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_GunMarkersSetInfo__gunMarkersFlags", 
    "_GunMarkersSetInfo__isFlagActivated", 
    "clientMarkerDataProvider", 
    "clientSPGMarkerDataProvider", 
    "dualAccMarkerDataProvider", 
    "isArtyHitActivated", 
    "isClientMarkerActivated", 
    "isEnabledInVideoMode", 
    "isServerMarkerActivated", 
    "serverMarkerDataProvider", 
    "serverSPGMarkerDataProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo._GunMarkersSetInfo__isFlagActivated

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo.isArtyHitActivated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo.isClientMarkerActivated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo.isEnabledInVideoMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo.isServerMarkerActivated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.SPGGunMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_createView", 
    "setScale"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.SPGGunMarkerComponent._createView

- Kind: method
- Signature: (self, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.SPGGunMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.SPGGunMarkerComponent.setScale

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.SPGGunMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.Type

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Generic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 64, 
  "attribute_names": [
    "_VehicleArenaInfoVO__compare", 
    "_VehicleArenaInfoVO__getInvitationStatus", 
    "_VehicleArenaInfoVO__getPlayerStatus", 
    "_VehicleArenaInfoVO__getVehicleStatus", 
    "_VehicleArenaInfoVO__prefixBadge", 
    "_VehicleArenaInfoVO__suffixBadge", 
    "_applyBotDisplayStatus", 
    "_applyBotName", 
    "badges", 
    "botDisplayStatus", 
    "classTagGetter", 
    "dogTag", 
    "dogTagModel", 
    "events", 
    "gameModeSpecific", 
    "getBadgeExtraInfo", 
    "getDisplayedClassTag", 
    "getDisplayedName", 
    "getIGRLabel", 
    "getImprovedRammingAnimationDamage", 
    "getPlayerStatusInTeam", 
    "getSquadID", 
    "getTypeInfo", 
    "hasDualAccuracy", 
    "invitationDeliveryStatus", 
    "isActionsDisabled", 
    "isAlive", 
    "isAutoShootGunVehicle", 
    "isChatCommandsDisabled", 
    "isDualGunVehicle", 
    "isEnemy", 
    "isObserver", 
    "isPlayer", 
    "isPlayerVehicle", 
    "isReady", 
    "isSPG", 
    "isSquadCreator", 
    "isSquadMan", 
    "isTeamKiller", 
    "isTwinGunVehicle", 
    "overriddenBadge", 
    "player", 
    "playerStatus", 
    "prebattleID", 
    "prestigeGradeMarkID", 
    "prestigeLevel", 
    "ranked", 
    "selectedBadge", 
    "selectedSuffixBadge", 
    "squadIndex", 
    "team", 
    "teamPanelMode", 
    "update", 
    "updateEvents", 
    "updateGameModeSpecificStats", 
    "updateInvitationStatus", 
    "updatePlayerStatus", 
    "updatePrestige", 
    "updateRanked", 
    "updateVehicleDogTag", 
    "updateVehicleStatus", 
    "vehicleID", 
    "vehicleStatus", 
    "vehicleType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._VehicleArenaInfoVO__compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._VehicleArenaInfoVO__getInvitationStatus

- Kind: method
- Signature: (forbidInBattleInvitations=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "forbidInBattleInvitations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._VehicleArenaInfoVO__getPlayerStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTeamKiller"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._VehicleArenaInfoVO__getVehicleStatus

- Kind: method
- Signature: (isAlive=, isAvatarReady=, stopRespawn=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "isAlive", 
      "isAvatarReady", 
      "stopRespawn"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._applyBotDisplayStatus

- Kind: method
- Signature: (self, classTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "classTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 847, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._applyBotName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getBadgeExtraInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getDisplayedClassTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getDisplayedName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 818, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getIGRLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getImprovedRammingAnimationDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getPlayerStatusInTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerTeam"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getSquadID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getTypeInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 799, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.hasDualAccuracy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isActionsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isAutoShootGunVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isChatCommandsDisabled

- Kind: method
- Signature: (self, isAlly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAlly"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isDualGunVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isEnemy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isPlayerVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 732, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isSPG

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isSquadCreator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isSquadMan

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prebattleID", 
      "playerTeam"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isTeamKiller

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerTeam"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isTwinGunVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.selectedBadge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.selectedSuffixBadge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "invalidate", 
      "events"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateGameModeSpecificStats

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateInvitationStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "invalidate", 
      "include", 
      "exclude", 
      "forbidInBattleInvitations"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "0", 
      "0", 
      "0", 
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updatePlayerStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "invalidate", 
      "isTeamKiller", 
      "isSquadMan"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "0", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updatePrestige

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "invalidate", 
      "prestigeLevel", 
      "prestigeGradeMarkID"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "0", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 642, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateRanked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "invalidate", 
      "ranked"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 616, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateVehicleDogTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "invalidate", 
      "dogTag"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateVehicleStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "invalidate", 
      "isAlive", 
      "isAvatarReady", 
      "stopRespawn"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "0", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VideoGunMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getViewSettings"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.DefaultGunMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VideoGunMarkerComponent.getViewSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VideoGunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 61, 
  "attribute_names": [
    "ACCURACY_GUN_ARCADE_MARKER_NAME", 
    "ACCURACY_GUN_MARKER_DEBUG_LINKAGE", 
    "ACCURACY_GUN_MARKER_LINKAGE", 
    "ACCURACY_GUN_SNIPER_MARKER_NAME", 
    "AIM_DAMAGE_STAGE_0", 
    "AIM_DAMAGE_STAGE_1", 
    "AIM_DAMAGE_STAGE_2", 
    "ARCADE_DUAL_ACC_GUN_MARKER_NAME", 
    "ARCADE_GUN_MARKER_NAME", 
    "ARTY_HIT_MARKER_LINKAGE", 
    "ARTY_HIT_MARKER_NAME", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_ARCADE_MARKER_NAME", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_MARKER_ARCADE_DEBUG_LINKAGE", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_MARKER_ARCADE_LINKAGE", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_MARKER_SNIPER_DEBUG_LINKAGE", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_MARKER_SNIPER_LINKAGE", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_SNIPER_MARKER_NAME", 
    "CHARGE_GUN_ARCADE_MARKER_NAME", 
    "CHARGE_GUN_MARKER_DEBUG_LINKAGE", 
    "CHARGE_GUN_MARKER_LINKAGE", 
    "CHARGE_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_ACCURACY_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_ACCURACY_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_ARCADE_GUN_MARKER_NAME", 
    "DEBUG_AUXILIARY_ROCKET_LAUNCHER_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_AUXILIARY_ROCKET_LAUNCHER_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_CHARGE_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_CHARGE_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_DUAL_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_DUAL_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_LOW_CHARGE_SHOT_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_LOW_CHARGE_SHOT_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_SNIPER_GUN_MARKER_NAME", 
    "DEBUG_SPG_GUN_MARKER_NAME", 
    "DEBUG_TWIN_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_TWIN_GUN_SNIPER_MARKER_NAME", 
    "DISPERSION_CIRCLE_RELOADING_TYPES", 
    "DUAL_GUN_ARCADE_MARKER_DEBUG_LINKAGE", 
    "DUAL_GUN_ARCADE_MARKER_LINKAGE", 
    "DUAL_GUN_ARCADE_MARKER_NAME", 
    "DUAL_GUN_SNIPER_MARKER_DEBUG_LINKAGE", 
    "DUAL_GUN_SNIPER_MARKER_LINKAGE", 
    "DUAL_GUN_SNIPER_MARKER_NAME", 
    "GUN_MARKER_DEBUG_LINKAGE", 
    "GUN_MARKER_LINKAGE", 
    "GUN_MARKER_SPG_DEBUG_LINKAGE", 
    "GUN_MARKER_SPG_LINKAGE", 
    "GUN_TAG_RELOADING_TYPES", 
    "GUN_TAG_SHOT_RESULT_TYPES", 
    "LOW_CHARGE_SHOT_GUN_ARCADE_MARKER_NAME", 
    "LOW_CHARGE_SHOT_GUN_MARKER_LINKAGE", 
    "LOW_CHARGE_SHOT_GUN_SNIPER_MARKER_NAME", 
    "PENETRATION_FX_LINKAGE", 
    "SNIPER_DUAL_ACC_GUN_MARKER_NAME", 
    "SNIPER_GUN_MARKER_NAME", 
    "SPG_GUN_MARKER_NAME", 
    "TWIN_GUN_ARCADE_MARKER_NAME", 
    "TWIN_GUN_MARKER_DEBUG_LINKAGE", 
    "TWIN_GUN_MARKER_LINKAGE", 
    "TWIN_GUN_SNIPER_MARKER_NAME", 
    "VIDEO_GUN_MARKER_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_createAccuracyGunMarkers", 
    "_createArcadeMarker", 
    "_createAuxiliaryRocketLauncherGunMarkers", 
    "_createChargeGunMarkers", 
    "_createDefaultMarkers", 
    "_createDualAccMarkers", 
    "_createDualGunMarkers", 
    "_createLowChargeShotGunMarkers", 
    "_createSPGMarker", 
    "_createSPGMarkers", 
    "_createSniperMarker", 
    "_createTwinGunMarkers", 
    "_getMarkerType", 
    "_hasDualAccuracyMarkers", 
    "create"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createAccuracyGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createArcadeMarker

- Kind: method
- Signature: (self, markerType, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerType", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createAuxiliaryRocketLauncherGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createChargeGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createDefaultMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createDualAccMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createDualGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createLowChargeShotGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createSPGMarker

- Kind: method
- Signature: (self, markerType, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerType", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createSPGMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createSniperMarker

- Kind: method
- Signature: (self, markerType, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerType", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createTwinGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._getMarkerType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._hasDualAccuracyMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_createAccuracyGunDebugMarkers", 
    "_createAccuracyGunMarkers", 
    "_createAuxiliaryRocketLauncherDebugMarkers", 
    "_createAuxiliaryRocketLauncherGunMarkers", 
    "_createChargeGuDebugnMarkers", 
    "_createChargeGunMarkers", 
    "_createDebugMarkers", 
    "_createDefaultMarkers", 
    "_createDualGunDebugMarkers", 
    "_createDualGunMarkers", 
    "_createLowChargeShotGunDebugMarkers", 
    "_createLowChargeShotGunMarkers", 
    "_createSPGDebugMarkers", 
    "_createSPGMarkers", 
    "_createTwinGunDebugMarkers", 
    "_createTwinGunMarkers", 
    "_hasDualAccuracyMarkers", 
    "_useDebugMarkers"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createAccuracyGunDebugMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createAccuracyGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createAuxiliaryRocketLauncherDebugMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createAuxiliaryRocketLauncherGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createChargeGuDebugnMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createChargeGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createDebugMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createDefaultMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createDualGunDebugMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createDualGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createLowChargeShotGunDebugMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createLowChargeShotGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createSPGDebugMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createSPGMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createTwinGunDebugMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createTwinGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._hasDualAccuracyMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._useDebugMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._EquipmentMarkersFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_createArtyHitMarker", 
    "create"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._EquipmentMarkersFactory._createArtyHitMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._EquipmentMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._EquipmentMarkersFactory.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._EquipmentMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_create", 
    "create", 
    "override"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories._create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "markersInfo", 
      "vehicleInfo", 
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories.create

- Kind: method
- Signature: (self, markersInfo, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markersInfo", 
      "vehicleInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories.override

- Kind: method
- Signature: (self, components, markersInfo, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "components", 
      "markersInfo", 
      "vehicleInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_components", 
    "_createMarker", 
    "_findMarker", 
    "_getMarkerDataProvider", 
    "_getSPGDataProvider", 
    "_markersInfo", 
    "_vehicleInfo", 
    "create"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory._createMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "componentClass", 
      "viewId", 
      "markerType", 
      "dataProvider", 
      "name", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory._findMarker

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory._getMarkerDataProvider

- Kind: method
- Signature: (self, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory._getSPGDataProvider

- Kind: method
- Signature: (self, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._OptionalMarkersFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_createVideoMarker", 
    "create"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._OptionalMarkersFactory._createVideoMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._OptionalMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._OptionalMarkersFactory.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._OptionalMarkersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._VIEW_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ARCADE", 
    "POSTMORTEM", 
    "SNIPER", 
    "STRATEGIC", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.createComponents

- Kind: function
- Signature: (markersInfo, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "markersInfo", 
      "vehicleInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.overrideComponents

- Kind: function
- Signature: (components, markersInfo, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "components", 
      "markersInfo", 
      "vehicleInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.useDefaultGunMarkers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/gun_marker_ctrl.py", 
    "first_line": 114, 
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

- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.DefaultGunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.DefaultGunMarkerComponent._createView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.DefaultGunMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GUN_MARKER_TYPE — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent._clearDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent._createView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent._setupDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.addView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.getMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.getName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.getScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.getViewID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.getViewSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.removeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.setDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.addView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.getComponentByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.getComponentByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.getComponentsNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.getViewSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.popComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.removeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.switch (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo._GunMarkersSetInfo__isFlagActivated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo.isArtyHitActivated (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo.isClientMarkerActivated (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo.isEnabledInVideoMode (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo.isServerMarkerActivated (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.SPGGunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.SPGGunMarkerComponent._createView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.SPGGunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.SPGGunMarkerComponent.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.SPGGunMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.Type — INHERITS → typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._VehicleArenaInfoVO__compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._VehicleArenaInfoVO__getInvitationStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._VehicleArenaInfoVO__getPlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._VehicleArenaInfoVO__getVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._applyBotDisplayStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._applyBotName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getBadgeExtraInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getDisplayedClassTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getDisplayedName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getIGRLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getImprovedRammingAnimationDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getPlayerStatusInTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getSquadID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getTypeInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.hasDualAccuracy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isActionsDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isAlive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isAutoShootGunVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isChatCommandsDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isDualGunVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isEnemy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isSPG (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isSquadCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isSquadMan (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isTeamKiller (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isTwinGunVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateGameModeSpecificStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateInvitationStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updatePrestige (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateRanked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateVehicleDogTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.selectedBadge (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.selectedSuffixBadge (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VideoGunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VideoGunMarkerComponent.getViewSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VideoGunMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.DefaultGunMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createAccuracyGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createArcadeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createAuxiliaryRocketLauncherGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createChargeGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createDefaultMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createDualAccMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createDualGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createLowChargeShotGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createSPGMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createSPGMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createSniperMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createTwinGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._getMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._hasDualAccuracyMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory.create (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createAccuracyGunDebugMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createAccuracyGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createAuxiliaryRocketLauncherDebugMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createAuxiliaryRocketLauncherGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createChargeGuDebugnMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createChargeGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createDebugMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createDefaultMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createDualGunDebugMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createDualGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createLowChargeShotGunDebugMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createLowChargeShotGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createSPGDebugMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createSPGMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createTwinGunDebugMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createTwinGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._hasDualAccuracyMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._useDebugMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._EquipmentMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._EquipmentMarkersFactory._createArtyHitMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._EquipmentMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._EquipmentMarkersFactory.create (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._EquipmentMarkersFactory — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories._create (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories.create (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories.override (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory._createMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory._findMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory._getMarkerDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory._getSPGDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory.create (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._OptionalMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._OptionalMarkersFactory._createVideoMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._OptionalMarkersFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._OptionalMarkersFactory.create (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._OptionalMarkersFactory — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._VIEW_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory — IMPORTS → BattleReplay (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:49Z | runtime_introspection | Read-only REPL inventory: 142 symbols and 139 relationships.
