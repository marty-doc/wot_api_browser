# cgf_components.marker_component runtime API

- Module: cgf_components.marker_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:36Z
- Symbols: 131
- Resources: 0

## Runtime symbols

### cgf_components.marker_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "APP_NAME_SPACE", 
    "AreaMarker", 
    "CGF", 
    "CombatMarker", 
    "CombatMarkerSystem", 
    "ComponentBitMask", 
    "ComponentProperty", 
    "EntitySync", 
    "Event", 
    "GFMarkersCreatorSystem", 
    "GamefaceMarkerComponent", 
    "IAppLoader", 
    "IBattleSessionProvider", 
    "IGuiLoader", 
    "IS_CGF_DUMP", 
    "IS_CLIENT", 
    "LobbyFlashMarker", 
    "LobbyFlashMarkerVisibility", 
    "LobbyMarkersSystem", 
    "LobbyMarkersVisibilitySystem", 
    "Math", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowLayer", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_currentPreviewVehicle", 
    "importlib", 
    "logging", 
    "math_utils", 
    "registerComponent", 
    "typing"
  ]
}

### cgf_components.marker_component.APP_NAME_SPACE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "RANGE", 
    "SF_BATTLE", 
    "SF_LOBBY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.marker_component.AreaMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "areaRadius", 
    "disappearingRadius", 
    "getDistanceToArea", 
    "reverseDisappearing"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
  ]
}

### cgf_components.marker_component.AreaMarker.areaRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.AreaMarker"
}

### cgf_components.marker_component.AreaMarker.disappearingRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.AreaMarker"
}

### cgf_components.marker_component.AreaMarker.getDistanceToArea

- Kind: method
- Signature: (self, observableVehiclePosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.AreaMarker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observableVehiclePosition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.AreaMarker.reverseDisappearing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.AreaMarker"
}

### cgf_components.marker_component.CombatMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "areaRadius", 
    "disappearanceRadius", 
    "distanceFieldColor", 
    "domain", 
    "editorTitle", 
    "group", 
    "offset", 
    "reverseDisappearing", 
    "shape"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.marker_component.CombatMarkerSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MarkerActivated", 
    "MarkerDeactivated", 
    "Reactions", 
    "_CombatMarkerSystem__guiSessionProvider", 
    "onAddedMarker", 
    "onRemovedMarker", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.marker_component.CombatMarkerSystem.onAddedMarker

- Kind: method
- Signature: (self, combatMarker, transform)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.CombatMarkerSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "combatMarker", 
      "transform"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.CombatMarkerSystem.onRemovedMarker

- Kind: method
- Signature: (self, combatMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.CombatMarkerSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "combatMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.CombatMarkerSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.CombatMarkerSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.ComponentBitMask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ANIM_SEQUENCE_MARKER", 
    "DIRECTION_INDICATOR", 
    "FULLSCREEN_MAP_MARKER", 
    "LIST", 
    "MARKER_2D", 
    "MINIMAP_MARKER", 
    "NONE", 
    "TERRAIN_MARKER"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### cgf_components.marker_component.ComponentProperty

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

### cgf_components.marker_component.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.ComponentProperty", 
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

### cgf_components.marker_component.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.ComponentProperty"
}

### cgf_components.marker_component.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.ComponentProperty"
}

### cgf_components.marker_component.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.marker_component.ComponentProperty"
}

### cgf_components.marker_component.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.marker_component.ComponentProperty"
}

### cgf_components.marker_component.GFMarkersCreatorSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MarkerActivated", 
    "MarkerDeactivated", 
    "Reactions", 
    "_GFMarkersCreatorSystem__gui", 
    "onMarkerAdded", 
    "onMarkerRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.marker_component.GFMarkersCreatorSystem.onMarkerAdded

- Kind: method
- Signature: (self, markerComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.GFMarkersCreatorSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.GFMarkersCreatorSystem.onMarkerRemoved

- Kind: method
- Signature: (self, markerComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.GFMarkersCreatorSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.GFMarkersCreatorSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.GFMarkersCreatorSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.GamefaceMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "viewKey", 
    "viewName", 
    "viewPath", 
    "visibleDistance", 
    "windowID"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.marker_component.GamefaceMarkerComponent.viewKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.GamefaceMarkerComponent"
}

### cgf_components.marker_component.GamefaceMarkerComponent.viewName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.GamefaceMarkerComponent"
}

### cgf_components.marker_component.GamefaceMarkerComponent.viewPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.GamefaceMarkerComponent"
}

### cgf_components.marker_component.GamefaceMarkerComponent.visibleDistance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.GamefaceMarkerComponent"
}

### cgf_components.marker_component.GamefaceMarkerComponent.windowID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.marker_component.GamefaceMarkerComponent"
}

### cgf_components.marker_component.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.marker_component.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.IBattleSessionProvider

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

### cgf_components.marker_component.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

### cgf_components.marker_component.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

### cgf_components.marker_component.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

### cgf_components.marker_component.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

### cgf_components.marker_component.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

### cgf_components.marker_component.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

### cgf_components.marker_component.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider", 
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

### cgf_components.marker_component.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.marker_component.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IGuiLoader"
}

### cgf_components.marker_component.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IGuiLoader"
}

### cgf_components.marker_component.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IGuiLoader"
}

### cgf_components.marker_component.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IGuiLoader"
}

### cgf_components.marker_component.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IGuiLoader"
}

### cgf_components.marker_component.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IGuiLoader"
}

### cgf_components.marker_component.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IGuiLoader"
}

### cgf_components.marker_component.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IGuiLoader"
}

### cgf_components.marker_component.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IGuiLoader"
}

### cgf_components.marker_component.IS_CGF_DUMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.marker_component.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.marker_component.LobbyFlashMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "icon", 
    "textKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.marker_component.LobbyFlashMarkerVisibility

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "heroTankMarkerGO", 
    "mainTankMarkerGO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.marker_component.LobbyMarkersSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "EntitySyncAccess", 
    "MarkerActivated", 
    "MarkerDeactivated", 
    "Reactions", 
    "_LobbyMarkersSystem__appLoader", 
    "_LobbyMarkersSystem__getMarkerView", 
    "_LobbyMarkersSystem__getRootEntity", 
    "handleMarkerAdded", 
    "handleMarkerRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.marker_component.LobbyMarkersSystem._LobbyMarkersSystem__getMarkerView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.LobbyMarkersSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.LobbyMarkersSystem._LobbyMarkersSystem__getRootEntity

- Kind: method
- Signature: (self, gameObject, entitySyncAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.LobbyMarkersSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameObject", 
      "entitySyncAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.LobbyMarkersSystem.handleMarkerAdded

- Kind: method
- Signature: (self, gameObject, flashMarkerComponent, transformComponent, entitySyncAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.LobbyMarkersSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameObject", 
      "flashMarkerComponent", 
      "transformComponent", 
      "entitySyncAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.LobbyMarkersSystem.handleMarkerRemoved

- Kind: method
- Signature: (self, gameObject, entitySyncAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.LobbyMarkersSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameObject", 
      "entitySyncAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.LobbyMarkersSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.LobbyMarkersSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.LobbyMarkersVisibilitySystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "Reactions", 
    "VisibilityAccess", 
    "VisibilityActivated", 
    "VisibilityDeactivated", 
    "_LobbyMarkersVisibilitySystem__activateMarkerFromHeroTank", 
    "_LobbyMarkersVisibilitySystem__activateMarkerFromNonHeroTank", 
    "_LobbyMarkersVisibilitySystem__onHeroTankAction", 
    "handleVisibilityAdded", 
    "handleVisibilityRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.marker_component.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__activateMarkerFromHeroTank

- Kind: method
- Signature: (component, gameObjectManager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.LobbyMarkersVisibilitySystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "component", 
      "gameObjectManager"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__activateMarkerFromNonHeroTank

- Kind: method
- Signature: (component, gameObjectManager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.LobbyMarkersVisibilitySystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "component", 
      "gameObjectManager"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__onHeroTankAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.LobbyMarkersVisibilitySystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameObject", 
      "visibilityComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.LobbyMarkersVisibilitySystem.handleVisibilityAdded

- Kind: method
- Signature: (self, gameObject, lobbyFlashMarkerVisibility)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.LobbyMarkersVisibilitySystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameObject", 
      "lobbyFlashMarkerVisibility"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.LobbyMarkersVisibilitySystem.handleVisibilityRemoved

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.LobbyMarkersVisibilitySystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameObject"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.LobbyMarkersVisibilitySystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.LobbyMarkersVisibilitySystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### cgf_components.marker_component.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### cgf_components.marker_component.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### cgf_components.marker_component.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### cgf_components.marker_component.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.WindowImpl"
}

### cgf_components.marker_component.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.marker_component.WindowImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.marker_component.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.WindowImpl"
}

### cgf_components.marker_component.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### cgf_components.marker_component._logger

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

### cgf_components.marker_component.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### cgf_components.marker_component.registerComponent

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

- cgf_components.marker_component.APP_NAME_SPACE — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.marker_component.AreaMarker — DECLARES_METHOD → cgf_components.marker_component.AreaMarker.getDistanceToArea (Runtime class dictionary)
- cgf_components.marker_component.AreaMarker — DECLARES_PROPERTY → cgf_components.marker_component.AreaMarker.areaRadius (Runtime property descriptor)
- cgf_components.marker_component.AreaMarker — DECLARES_PROPERTY → cgf_components.marker_component.AreaMarker.disappearingRadius (Runtime property descriptor)
- cgf_components.marker_component.AreaMarker — DECLARES_PROPERTY → cgf_components.marker_component.AreaMarker.reverseDisappearing (Runtime property descriptor)
- cgf_components.marker_component.AreaMarker — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase (Runtime class __bases__)
- cgf_components.marker_component.CombatMarkerSystem — DECLARES_METHOD → cgf_components.marker_component.CombatMarkerSystem.onAddedMarker (Runtime class dictionary)
- cgf_components.marker_component.CombatMarkerSystem — DECLARES_METHOD → cgf_components.marker_component.CombatMarkerSystem.onRemovedMarker (Runtime class dictionary)
- cgf_components.marker_component.CombatMarkerSystem — DECLARES_METHOD → cgf_components.marker_component.CombatMarkerSystem.update (Runtime class dictionary)
- cgf_components.marker_component.CombatMarkerSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.marker_component.CombatMarker — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.marker_component.ComponentBitMask — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- cgf_components.marker_component.ComponentProperty — DECLARES_METHOD → cgf_components.marker_component.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.marker_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.marker_component.ComponentProperty.index (Runtime property descriptor)
- cgf_components.marker_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.marker_component.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.marker_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.marker_component.ComponentProperty.name (Runtime property descriptor)
- cgf_components.marker_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.marker_component.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.marker_component.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.marker_component.GFMarkersCreatorSystem — DECLARES_METHOD → cgf_components.marker_component.GFMarkersCreatorSystem.onMarkerAdded (Runtime class dictionary)
- cgf_components.marker_component.GFMarkersCreatorSystem — DECLARES_METHOD → cgf_components.marker_component.GFMarkersCreatorSystem.onMarkerRemoved (Runtime class dictionary)
- cgf_components.marker_component.GFMarkersCreatorSystem — DECLARES_METHOD → cgf_components.marker_component.GFMarkersCreatorSystem.update (Runtime class dictionary)
- cgf_components.marker_component.GFMarkersCreatorSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.marker_component.GamefaceMarkerComponent — DECLARES_PROPERTY → cgf_components.marker_component.GamefaceMarkerComponent.viewKey (Runtime property descriptor)
- cgf_components.marker_component.GamefaceMarkerComponent — DECLARES_PROPERTY → cgf_components.marker_component.GamefaceMarkerComponent.viewName (Runtime property descriptor)
- cgf_components.marker_component.GamefaceMarkerComponent — DECLARES_PROPERTY → cgf_components.marker_component.GamefaceMarkerComponent.viewPath (Runtime property descriptor)
- cgf_components.marker_component.GamefaceMarkerComponent — DECLARES_PROPERTY → cgf_components.marker_component.GamefaceMarkerComponent.visibleDistance (Runtime property descriptor)
- cgf_components.marker_component.GamefaceMarkerComponent — DECLARES_PROPERTY → cgf_components.marker_component.GamefaceMarkerComponent.windowID (Runtime property descriptor)
- cgf_components.marker_component.GamefaceMarkerComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.marker_component.IAppLoader — DECLARES_METHOD → cgf_components.marker_component.IAppLoader.attachCursor (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader — DECLARES_METHOD → cgf_components.marker_component.IAppLoader.changeSpace (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader — DECLARES_METHOD → cgf_components.marker_component.IAppLoader.createBattle (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader — DECLARES_METHOD → cgf_components.marker_component.IAppLoader.createLobby (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader — DECLARES_METHOD → cgf_components.marker_component.IAppLoader.destroyBattle (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader — DECLARES_METHOD → cgf_components.marker_component.IAppLoader.destroyLobby (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader — DECLARES_METHOD → cgf_components.marker_component.IAppLoader.detachCursor (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader — DECLARES_METHOD → cgf_components.marker_component.IAppLoader.fini (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader — DECLARES_METHOD → cgf_components.marker_component.IAppLoader.getApp (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader — DECLARES_METHOD → cgf_components.marker_component.IAppLoader.getAppStateID (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader — DECLARES_METHOD → cgf_components.marker_component.IAppLoader.getDefBattleApp (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader — DECLARES_METHOD → cgf_components.marker_component.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader — DECLARES_METHOD → cgf_components.marker_component.IAppLoader.getSpaceID (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader — DECLARES_METHOD → cgf_components.marker_component.IAppLoader.getWaitingWorker (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader — DECLARES_METHOD → cgf_components.marker_component.IAppLoader.handleKey (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader — DECLARES_METHOD → cgf_components.marker_component.IAppLoader.init (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader — DECLARES_METHOD → cgf_components.marker_component.IAppLoader.showLobby (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader — DECLARES_METHOD → cgf_components.marker_component.IAppLoader.switchAccountEntity (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader — DECLARES_METHOD → cgf_components.marker_component.IAppLoader.syncCursor (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.exit (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.start (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.stop (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_METHOD → cgf_components.marker_component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.marker_component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.marker_component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.marker_component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.marker_component.IBattleSessionProvider.invitations (Runtime property descriptor)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.marker_component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- cgf_components.marker_component.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.marker_component.IBattleSessionProvider.shared (Runtime property descriptor)
- cgf_components.marker_component.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.marker_component.IGuiLoader — DECLARES_METHOD → cgf_components.marker_component.IGuiLoader.fini (Runtime class dictionary)
- cgf_components.marker_component.IGuiLoader — DECLARES_METHOD → cgf_components.marker_component.IGuiLoader.init (Runtime class dictionary)
- cgf_components.marker_component.IGuiLoader — DECLARES_PROPERTY → cgf_components.marker_component.IGuiLoader.entitiesFactory (Runtime property descriptor)
- cgf_components.marker_component.IGuiLoader — DECLARES_PROPERTY → cgf_components.marker_component.IGuiLoader.formatters (Runtime property descriptor)
- cgf_components.marker_component.IGuiLoader — DECLARES_PROPERTY → cgf_components.marker_component.IGuiLoader.layoutManager (Runtime property descriptor)
- cgf_components.marker_component.IGuiLoader — DECLARES_PROPERTY → cgf_components.marker_component.IGuiLoader.resourceManager (Runtime property descriptor)
- cgf_components.marker_component.IGuiLoader — DECLARES_PROPERTY → cgf_components.marker_component.IGuiLoader.scale (Runtime property descriptor)
- cgf_components.marker_component.IGuiLoader — DECLARES_PROPERTY → cgf_components.marker_component.IGuiLoader.systemLocale (Runtime property descriptor)
- cgf_components.marker_component.IGuiLoader — DECLARES_PROPERTY → cgf_components.marker_component.IGuiLoader.tutorial (Runtime property descriptor)
- cgf_components.marker_component.IGuiLoader — DECLARES_PROPERTY → cgf_components.marker_component.IGuiLoader.uiLogger (Runtime property descriptor)
- cgf_components.marker_component.IGuiLoader — DECLARES_PROPERTY → cgf_components.marker_component.IGuiLoader.windowsManager (Runtime property descriptor)
- cgf_components.marker_component.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.marker_component.LobbyFlashMarkerVisibility — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.marker_component.LobbyFlashMarker — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.marker_component.LobbyMarkersSystem — DECLARES_METHOD → cgf_components.marker_component.LobbyMarkersSystem._LobbyMarkersSystem__getMarkerView (Runtime class dictionary)
- cgf_components.marker_component.LobbyMarkersSystem — DECLARES_METHOD → cgf_components.marker_component.LobbyMarkersSystem._LobbyMarkersSystem__getRootEntity (Runtime class dictionary)
- cgf_components.marker_component.LobbyMarkersSystem — DECLARES_METHOD → cgf_components.marker_component.LobbyMarkersSystem.handleMarkerAdded (Runtime class dictionary)
- cgf_components.marker_component.LobbyMarkersSystem — DECLARES_METHOD → cgf_components.marker_component.LobbyMarkersSystem.handleMarkerRemoved (Runtime class dictionary)
- cgf_components.marker_component.LobbyMarkersSystem — DECLARES_METHOD → cgf_components.marker_component.LobbyMarkersSystem.update (Runtime class dictionary)
- cgf_components.marker_component.LobbyMarkersSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.marker_component.LobbyMarkersVisibilitySystem — DECLARES_METHOD → cgf_components.marker_component.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__activateMarkerFromHeroTank (Runtime class dictionary)
- cgf_components.marker_component.LobbyMarkersVisibilitySystem — DECLARES_METHOD → cgf_components.marker_component.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__activateMarkerFromNonHeroTank (Runtime class dictionary)
- cgf_components.marker_component.LobbyMarkersVisibilitySystem — DECLARES_METHOD → cgf_components.marker_component.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__onHeroTankAction (Runtime class dictionary)
- cgf_components.marker_component.LobbyMarkersVisibilitySystem — DECLARES_METHOD → cgf_components.marker_component.LobbyMarkersVisibilitySystem.handleVisibilityAdded (Runtime class dictionary)
- cgf_components.marker_component.LobbyMarkersVisibilitySystem — DECLARES_METHOD → cgf_components.marker_component.LobbyMarkersVisibilitySystem.handleVisibilityRemoved (Runtime class dictionary)
- cgf_components.marker_component.LobbyMarkersVisibilitySystem — DECLARES_METHOD → cgf_components.marker_component.LobbyMarkersVisibilitySystem.update (Runtime class dictionary)
- cgf_components.marker_component.LobbyMarkersVisibilitySystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.marker_component.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- cgf_components.marker_component.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- cgf_components.marker_component.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- cgf_components.marker_component.WindowImpl — DECLARES_METHOD → cgf_components.marker_component.WindowImpl._onClosed (Runtime class dictionary)
- cgf_components.marker_component.WindowImpl — DECLARES_METHOD → cgf_components.marker_component.WindowImpl._onDecoratorReady (Runtime class dictionary)
- cgf_components.marker_component.WindowImpl — DECLARES_METHOD → cgf_components.marker_component.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- cgf_components.marker_component.WindowImpl — DECLARES_METHOD → cgf_components.marker_component.WindowImpl._onMinimize (Runtime class dictionary)
- cgf_components.marker_component.WindowImpl — DECLARES_METHOD → cgf_components.marker_component.WindowImpl.cascade (Runtime class dictionary)
- cgf_components.marker_component.WindowImpl — DECLARES_METHOD → cgf_components.marker_component.WindowImpl.center (Runtime class dictionary)
- cgf_components.marker_component.WindowImpl — DECLARES_METHOD → cgf_components.marker_component.WindowImpl.move (Runtime class dictionary)
- cgf_components.marker_component.WindowImpl — DECLARES_PROPERTY → cgf_components.marker_component.WindowImpl.area (Runtime property descriptor)
- cgf_components.marker_component.WindowImpl — DECLARES_PROPERTY → cgf_components.marker_component.WindowImpl.windowModel (Runtime property descriptor)
- cgf_components.marker_component.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- cgf_components.marker_component.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- cgf_components.marker_component — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components.marker_component — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- cgf_components.marker_component — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.marker_component — IMPORTS → EntitySync (Runtime module namespace reference)
- cgf_components.marker_component — IMPORTS → Event (Runtime module namespace reference)
- cgf_components.marker_component — IMPORTS → Math (Runtime module namespace reference)
- cgf_components.marker_component — IMPORTS → helpers.dependency (Runtime module namespace reference)
- cgf_components.marker_component — IMPORTS → importlib (Runtime module namespace reference)
- cgf_components.marker_component — IMPORTS → logging (Runtime module namespace reference)
- cgf_components.marker_component — IMPORTS → math_utils (Runtime module namespace reference)
- cgf_components.marker_component — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:36Z | runtime_introspection | Read-only REPL inventory: 131 symbols and 136 relationships.
