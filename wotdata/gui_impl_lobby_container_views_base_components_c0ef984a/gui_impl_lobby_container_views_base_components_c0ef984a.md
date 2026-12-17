# gui.impl.lobby.container_views.base.components runtime API

- Module: gui.impl.lobby.container_views.base.components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:30Z
- Symbols: 95
- Resources: 0

## Runtime symbols

### gui.impl.lobby.container_views.base.components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ComponentBase", 
    "ContainerBase", 
    "ContainerLifecycleEvents", 
    "Event", 
    "InteractionController", 
    "SoftException", 
    "ViewImpl", 
    "ref", 
    "typing"
  ]
}

### gui.impl.lobby.container_views.base.components.ComponentBase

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

### gui.impl.lobby.container_views.base.components.ComponentBase._ComponentBase__subscribeToLifecycleEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase._ComponentBase__unsubscribeFromLifecycleEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase._getViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase._swapStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase.refreshView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase.setData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase", 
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

### gui.impl.lobby.container_views.base.components.ComponentBase.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase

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

### gui.impl.lobby.container_views.base.components.ContainerBase._ContainerBase__addComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase._ContainerBase__callComponentMethod

- Kind: method
- Signature: (self, method, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase._ContainerBase__createIterationController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase._ContainerBase__removeComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase._getComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase._getContext

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase._getInteractionControllerCls

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase._swapStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerBase.interactionCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase.lifecycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase", 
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

### gui.impl.lobby.container_views.base.components.ContainerLifecycleEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "debugEvents", 
    "events"
  ], 
  "bases": [
    "events_container.EventsContainer"
  ]
}

### gui.impl.lobby.container_views.base.components.ContainerLifecycleEvents.debugEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerLifecycleEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.container_views.base.components.ContainerLifecycleEvents.events

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerLifecycleEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/events.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.container_views.base.components.Event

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

### gui.impl.lobby.container_views.base.components.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.Event", 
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

### gui.impl.lobby.container_views.base.components.InteractionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getEvents", 
    "_getEventsProvider", 
    "context", 
    "eventsProvider", 
    "itemsCache", 
    "refresh", 
    "subscribe", 
    "unsubscribe", 
    "view"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.container_views.base.components.InteractionController._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.InteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/controllers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.container_views.base.components.InteractionController._getEventsProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.InteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/controllers.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.container_views.base.components.InteractionController.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.InteractionController"
}

### gui.impl.lobby.container_views.base.components.InteractionController.eventsProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.InteractionController"
}

### gui.impl.lobby.container_views.base.components.InteractionController.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.InteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/controllers.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.container_views.base.components.InteractionController.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.InteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/controllers.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.container_views.base.components.InteractionController.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.InteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/controllers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.container_views.base.components.InteractionController.view

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.InteractionController"
}

### gui.impl.lobby.container_views.base.components.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.impl.lobby.container_views.base.components.ViewImpl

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

### gui.impl.lobby.container_views.base.components.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl", 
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

### gui.impl.lobby.container_views.base.components.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl", 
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

### gui.impl.lobby.container_views.base.components.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl", 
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

### gui.impl.lobby.container_views.base.components.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl", 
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

### gui.impl.lobby.container_views.base.components.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl", 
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

### gui.impl.lobby.container_views.base.components.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl", 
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

### gui.impl.lobby.container_views.base.components.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl", 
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

### gui.impl.lobby.container_views.base.components.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl", 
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

### gui.impl.lobby.container_views.base.components.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl", 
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

### gui.impl.lobby.container_views.base.components.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl", 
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

### gui.impl.lobby.container_views.base.components.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl", 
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

### gui.impl.lobby.container_views.base.components.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl", 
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

### gui.impl.lobby.container_views.base.components.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl", 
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

### gui.impl.lobby.container_views.base.components.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl", 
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

### gui.impl.lobby.container_views.base.components.ref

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase._ComponentBase__subscribeToLifecycleEvents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase._ComponentBase__unsubscribeFromLifecycleEvents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase._finalize (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase._getViewModel (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase._initialize (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase._onFocus (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase._onHidden (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase._onLoaded (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase._onReady (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase._onShown (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase._subscribe (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase._swapShowingStates (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase._swapStates (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase.createPopOver (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase.createToolTip (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase.refreshView (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ComponentBase.setData (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.components.ComponentBase.context (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.components.ComponentBase.events (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.components.ComponentBase.key (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.components.ComponentBase.parent (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.ComponentBase — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.components.ComponentBase.viewModel (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.ComponentBase — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase._ContainerBase__addComponents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase._ContainerBase__callComponentMethod (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase._ContainerBase__createIterationController (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase._ContainerBase__removeComponents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase._finalize (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase._getComponents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase._getContext (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase._getInteractionControllerCls (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase._initialize (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase._onFocus (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase._onHidden (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase._onLoaded (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase._onReady (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase._onShown (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase._subscribe (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase._swapShowingStates (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase._swapStates (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase.createPopOver (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase.createToolTip (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerBase.refresh (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.components.ContainerBase.components (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.components.ContainerBase.context (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.components.ContainerBase.interactionCtrl (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.ContainerBase — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.components.ContainerBase.lifecycleEvents (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.ContainerBase — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.container_views.base.components.ContainerLifecycleEvents — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerLifecycleEvents.debugEvents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerLifecycleEvents — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ContainerLifecycleEvents.events (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerLifecycleEvents — INHERITS → events_container.EventsContainer (Runtime class __bases__)
- gui.impl.lobby.container_views.base.components.Event — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.Event.clear (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.container_views.base.components.InteractionController — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.InteractionController._getEvents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.InteractionController — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.InteractionController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.InteractionController — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.InteractionController.refresh (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.InteractionController — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.InteractionController.subscribe (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.InteractionController — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.InteractionController.unsubscribe (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.InteractionController — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.components.InteractionController.context (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.InteractionController — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.components.InteractionController.eventsProvider (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.InteractionController — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.components.InteractionController.view (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.InteractionController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.container_views.base.components.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.impl.lobby.container_views.base.components.ViewImpl — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl — DECLARES_METHOD → gui.impl.lobby.container_views.base.components.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.container_views.base.components.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.container_views.base.components.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.container_views.base.components.ref — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.container_views.base.components — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:30Z | runtime_introspection | Read-only REPL inventory: 95 symbols and 97 relationships.
