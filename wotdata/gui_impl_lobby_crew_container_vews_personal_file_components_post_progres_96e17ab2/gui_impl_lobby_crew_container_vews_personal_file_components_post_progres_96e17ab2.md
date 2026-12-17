# gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component runtime API

- Module: gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:37Z
- Symbols: 82
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ComponentBase", 
    "GUI_ITEM_TYPE", 
    "IAppLoader", 
    "IItemsCache", 
    "PostProgressionTooltip", 
    "PostProgressionWidgetComponent", 
    "R", 
    "REQ_CRITERIA", 
    "crewBooksViewedCache", 
    "dependency", 
    "first", 
    "typing"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ComponentBase__subscribeToLifecycleEvents", 
    "_ComponentBase__unsubscribeFromLifecycleEvents", 
    "_fillViewModel", 
    "_finalize", 
    "_getEvents", 
    "_getViewModel", 
    "_initialize", 
    "_onFocus", 
    "_onHidden", 
    "_onLoaded", 
    "_onLoading", 
    "_onReady", 
    "_onShown", 
    "_subscribe", 
    "_swapShowingStates", 
    "_swapStates", 
    "_unsubscribe", 
    "context", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "events", 
    "key", 
    "parent", 
    "refreshView", 
    "setData", 
    "viewModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._ComponentBase__subscribeToLifecycleEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._ComponentBase__unsubscribeFromLifecycleEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._getViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._swapStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase"
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase"
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase"
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase"
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.refreshView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "translatedViewModel"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.setData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase"
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.GUI_ITEM_TYPE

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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader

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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache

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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache"
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache"
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache", 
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

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache"
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_itemsCache", 
    "_onLoading", 
    "_tankmanID", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionTooltip._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/post_progression_tooltip.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/post_progression_tooltip.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionTooltip"
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_appLoader", 
    "_fillViewModel", 
    "_getEvents", 
    "_getViewModel", 
    "_itemsCache", 
    "_onWidgetClick", 
    "_setPostProgression", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ComponentBase"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/components/post_progression_widget_component.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/components/post_progression_widget_component.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent._getViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/components/post_progression_widget_component.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent._onWidgetClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/components/post_progression_widget_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent._setPostProgression

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/components/post_progression_widget_component.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/components/post_progression_widget_component.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.crewBooksViewedCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/crew_books_helper.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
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

- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._ComponentBase__subscribeToLifecycleEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._ComponentBase__unsubscribeFromLifecycleEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._onFocus (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._onHidden (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._onLoaded (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._onReady (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._onShown (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._swapShowingStates (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._swapStates (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.refreshView (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.setData (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.context (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.events (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.key (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.parent (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.ComponentBase — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionTooltip — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionTooltip._fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionTooltip — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionTooltip — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent._onWidgetClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent._setPostProgression (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.PostProgressionWidgetComponent — INHERITS → gui.impl.lobby.container_views.base.components.ComponentBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.personal_file.components.post_progression_widget_component — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:37Z | runtime_introspection | Read-only REPL inventory: 82 symbols and 81 relationships.
