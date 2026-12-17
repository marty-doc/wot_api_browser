# gui.impl.lobby.crew.container_vews.personal_file.personal_file_view runtime API

- Module: gui.impl.lobby.crew.container_vews.personal_file.personal_file_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:40Z
- Symbols: 182
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BigWorld", 
    "ContainerBase", 
    "IAppLoader", 
    "IItemsCache", 
    "IPersonalTab", 
    "PersonalFileInteractionController", 
    "PersonalFileView", 
    "PersonalFileViewContext", 
    "PersonalFileViewModel", 
    "PostProgressionWidgetComponent", 
    "R", 
    "SkillMatrixComponent", 
    "TankmanInfoComponent", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "backport", 
    "dependency", 
    "g_playerEvents", 
    "typing"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_ContainerBase__addComponents", 
    "_ContainerBase__callComponentMethod", 
    "_ContainerBase__createIterationController", 
    "_ContainerBase__removeComponents", 
    "_fillViewModel", 
    "_finalize", 
    "_getComponents", 
    "_getContext", 
    "_getInteractionControllerCls", 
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
    "components", 
    "context", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "interactionCtrl", 
    "lifecycleEvents", 
    "refresh"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._ContainerBase__addComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._ContainerBase__callComponentMethod

- Kind: method
- Signature: (self, method, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "event"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._ContainerBase__createIterationController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._ContainerBase__removeComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._getComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._getContext

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._getInteractionControllerCls

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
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
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._swapStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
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
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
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
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.interactionCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.lifecycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader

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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache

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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IPersonalTab

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onChangeTankman", 
    "onStopAnimations"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IPersonalTab.onChangeTankman

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IPersonalTab", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/__init__.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IPersonalTab.onStopAnimations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IPersonalTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/__init__.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_PersonalFileInteractionController__guiLoader", 
    "_PersonalFileInteractionController__isPerksResetDialogLoading", 
    "_getEvents", 
    "_getEventsProvider", 
    "_onCacheResync", 
    "_onIncreaseClick", 
    "_onResetClick", 
    "_onSetAnimationInProgress", 
    "_onSkillClick", 
    "_onSkillsTrained", 
    "_onWidgetClick", 
    "getCrewAssistSortSelection", 
    "onChangeTankman", 
    "onStopAnimations", 
    "setCrewAssistSortSelection"
  ], 
  "bases": [
    "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/controller.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._getEventsProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/controller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onCacheResync

- Kind: method
- Signature: (self, reason, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/controller.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onIncreaseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/controller.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onResetClick

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onSetAnimationInProgress

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/controller.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onSkillClick

- Kind: method
- Signature: (self, tankmanInvID, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanInvID", 
      "role"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/controller.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onSkillsTrained

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/controller.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onWidgetClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/controller.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController.getCrewAssistSortSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController.onChangeTankman

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/controller.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController.onStopAnimations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/controller.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController.setCrewAssistSortSelection

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/controller.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "TITLE", 
    "_PersonalFileView__appLoader", 
    "_PersonalFileView__clearAnimationData", 
    "_PersonalFileView__hasPendingRefresh", 
    "_PersonalFileView__isAnimationShowing", 
    "_PersonalFileView__onDisconnected", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_finalize", 
    "_getComponents", 
    "_getContext", 
    "_getEvents", 
    "_getInteractionControllerCls", 
    "hideContent", 
    "itemsCache", 
    "onChangeTankman", 
    "onStopAnimations", 
    "refresh", 
    "setAnimationInProgress", 
    "showContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ContainerBase", 
    "gui.impl.lobby.crew.personal_case.IPersonalTab", 
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._PersonalFileView__clearAnimationData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skipped"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._PersonalFileView__onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._getComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._getContext

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._getInteractionControllerCls

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.hideContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.onChangeTankman

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.onStopAnimations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.setAnimationInProgress

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.showContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_availableSkillsCount", 
    "_calcSkillsCountAndLevel", 
    "_lastSkillLevel", 
    "_skillAnimationsSkipped", 
    "availableSkillsCount", 
    "getInstalledBooster", 
    "hasDropSkillDiscount", 
    "hasIncreaseDiscount", 
    "lastSkillLevel", 
    "resetDisabled", 
    "skillAnimationsSkipped", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext._calcSkillsCountAndLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/context.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.availableSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.getInstalledBooster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/context.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.hasDropSkillDiscount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.hasIncreaseDiscount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.lastSkillLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.resetDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.skillAnimationsSkipped

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "skillAnimationsSkipped"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/context.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getHasPostProgression", 
    "getIsPostProgressionAnimated", 
    "getIsTankmanInVehicle", 
    "getPostProgressionType", 
    "getSkillsEfficiency", 
    "getSkillsType", 
    "getTankmanId", 
    "getTankmanInfoType", 
    "postProgression", 
    "setHasPostProgression", 
    "setIsPostProgressionAnimated", 
    "setIsTankmanInVehicle", 
    "setSkillsEfficiency", 
    "setTankmanId", 
    "skills", 
    "tankmanInfo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_file_view_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getHasPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_file_view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getIsPostProgressionAnimated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_file_view_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getIsTankmanInVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_file_view_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getPostProgressionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_file_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getSkillsEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_file_view_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getSkillsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_file_view_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getTankmanId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_file_view_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getTankmanInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_file_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.setHasPostProgression

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_file_view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.setIsPostProgressionAnimated

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_file_view_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.setIsTankmanInVehicle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_file_view_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.setSkillsEfficiency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_file_view_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.setTankmanId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_file_view_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.tankmanInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent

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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent._getViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent._onWidgetClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent._setPostProgression

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent", 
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

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_fillBonusSkills", 
    "_fillGroupDirective", 
    "_fillMajorSkills", 
    "_fillSkillsGroupModel", 
    "_fillViewModel", 
    "_getEvents", 
    "_getSkillAnimationType", 
    "_getSkillModel", 
    "_getViewModel", 
    "_onFocus", 
    "_onIncrease", 
    "_onReset", 
    "_onSetAnimationInProgress", 
    "_onSkillClick", 
    "appLoader", 
    "createToolTip", 
    "createToolTipContent", 
    "itemsCache"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ComponentBase"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._fillBonusSkills

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/components/skill_matrix_component.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._fillGroupDirective

- Kind: method
- Signature: (self, vm, role, isMajorRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vm", 
      "role", 
      "isMajorRole"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/components/skill_matrix_component.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._fillMajorSkills

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/components/skill_matrix_component.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._fillSkillsGroupModel

- Kind: method
- Signature: (self, role, skills, gm, skillsLevels)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "role", 
      "skills", 
      "gm", 
      "skillsLevels"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/components/skill_matrix_component.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/components/skill_matrix_component.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/components/skill_matrix_component.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._getSkillAnimationType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tankmanSkillModel", 
      "index", 
      "isBonus"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/components/skill_matrix_component.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._getSkillModel

- Kind: method
- Signature: (self, skill, level, role, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "skill", 
      "level", 
      "role", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/components/skill_matrix_component.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._getViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/components/skill_matrix_component.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/components/skill_matrix_component.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._onIncrease

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/components/skill_matrix_component.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._onReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/components/skill_matrix_component.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._onSetAnimationInProgress

- Kind: method
- Signature: (self, kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "kwargs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/components/skill_matrix_component.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._onSkillClick

- Kind: method
- Signature: (self, kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "kwargs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/components/skill_matrix_component.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/components/skill_matrix_component.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/components/skill_matrix_component.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_appLoader", 
    "_fillViewModel", 
    "_getEvents", 
    "_getViewModel", 
    "_itemsCache", 
    "_onChangeVehicle", 
    "_onPlayUniqueVoice", 
    "_onRetrain", 
    "_setTankmanInfo", 
    "_setVehicleInfo", 
    "createToolTip", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ComponentBase"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/common/tankman_info_component.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/common/tankman_info_component.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._getViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/common/tankman_info_component.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._onChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/common/tankman_info_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._onPlayUniqueVoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/common/tankman_info_component.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._onRetrain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/common/tankman_info_component.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._setTankmanInfo

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/common/tankman_info_component.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._setVehicleInfo

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/common/tankman_info_component.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/common/tankman_info_component.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/common/tankman_info_component.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._ContainerBase__addComponents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._ContainerBase__callComponentMethod (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._ContainerBase__createIterationController (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._ContainerBase__removeComponents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._getComponents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._getContext (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._getInteractionControllerCls (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onFocus (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onHidden (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onLoaded (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onReady (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onShown (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._swapShowingStates (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._swapStates (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.refresh (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.components (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.context (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.interactionCtrl (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.lifecycleEvents (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IPersonalTab — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IPersonalTab.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IPersonalTab — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IPersonalTab.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IPersonalTab — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onCacheResync (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onIncreaseClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onResetClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onSetAnimationInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onSkillClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onSkillsTrained (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onWidgetClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController.getCrewAssistSortSelection (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController.setCrewAssistSortSelection (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController — INHERITS → gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext._calcSkillsCountAndLevel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.getInstalledBooster (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.availableSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.hasDropSkillDiscount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.hasIncreaseDiscount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.lastSkillLevel (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.resetDisabled (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.skillAnimationsSkipped (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext — INHERITS → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getHasPostProgression (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getIsPostProgressionAnimated (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getIsTankmanInVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getPostProgressionType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getSkillsEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getSkillsType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getTankmanId (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getTankmanInfoType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.setHasPostProgression (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.setIsPostProgressionAnimated (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.setIsTankmanInVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.setSkillsEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.setTankmanId (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.postProgression (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.skills (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.tankmanInfo (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._PersonalFileView__clearAnimationData (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._PersonalFileView__onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._getComponents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._getContext (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._getInteractionControllerCls (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.hideContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.refresh (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.setAnimationInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.showContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView — INHERITS → gui.impl.lobby.container_views.base.components.ContainerBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView — INHERITS → gui.impl.lobby.crew.personal_case.IPersonalTab (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent._onWidgetClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent._setPostProgression (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent — INHERITS → gui.impl.lobby.container_views.base.components.ComponentBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._fillBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._fillGroupDirective (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._fillMajorSkills (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._fillSkillsGroupModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._getSkillAnimationType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._getSkillModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._onFocus (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._onIncrease (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._onReset (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._onSetAnimationInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._onSkillClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent — INHERITS → gui.impl.lobby.container_views.base.components.ComponentBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._onChangeVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._onPlayUniqueVoice (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._onRetrain (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._setTankmanInfo (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._setVehicleInfo (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent — INHERITS → gui.impl.lobby.container_views.base.components.ComponentBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:40Z | runtime_introspection | Read-only REPL inventory: 182 symbols and 189 relationships.
