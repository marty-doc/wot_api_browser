# gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component runtime API

- Module: gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:41Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BooksListComponent", 
    "ComponentBase", 
    "CrewBookMouseTooltip", 
    "QuickTrainingLostXpTooltip", 
    "R", 
    "TrainingBookModel", 
    "backport", 
    "jsonArgsConverter", 
    "typing"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BooksListComponent__fillBookItemModel", 
    "_fillViewModel", 
    "_getEvents", 
    "_getViewModel", 
    "_onBookMouseEnter", 
    "_onBookSelected", 
    "_onBuyBook", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ComponentBase"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._BooksListComponent__fillBookItemModel

- Kind: method
- Signature: (self, book, rewardBook, hiddenItems, canUseBook, isDisabled, hasError, hasMaxedTankmen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "book", 
      "rewardBook", 
      "hiddenItems", 
      "canUseBook", 
      "isDisabled", 
      "hasError", 
      "hasMaxedTankmen"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/books_list_component.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/books_list_component.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/books_list_component.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._getViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/books_list_component.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._onBookMouseEnter

- Kind: method
- Signature: (self, jsonData, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jsonData"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/utils.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._onBookSelected

- Kind: method
- Signature: (self, jsonData, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jsonData"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/utils.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._onBuyBook

- Kind: method
- Signature: (self, jsonData, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jsonData"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/utils.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/books_list_component.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase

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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._ComponentBase__subscribeToLifecycleEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._ComponentBase__unsubscribeFromLifecycleEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._getViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._swapStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.refreshView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.setData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase", 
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

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.CrewBookMouseTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.QuickTrainingLostXpTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.QuickTrainingLostXpTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.QuickTrainingLostXpTooltip"
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_initialize", 
    "getAdditionalText", 
    "getAvailableCount", 
    "getBookAddedXp", 
    "getCanAddMoreBooks", 
    "getCanBuyBook", 
    "getHasError", 
    "getHasPotentialLoss", 
    "getIcon", 
    "getIntCD", 
    "getIsDisabled", 
    "getIsPersonal", 
    "getIsPostProgressionShown", 
    "getMainText", 
    "getPostProgressionClaimCount", 
    "getSelectedCount", 
    "getTitle", 
    "getType", 
    "setAdditionalText", 
    "setAvailableCount", 
    "setBookAddedXp", 
    "setCanAddMoreBooks", 
    "setCanBuyBook", 
    "setHasError", 
    "setHasPotentialLoss", 
    "setIcon", 
    "setIntCD", 
    "setIsDisabled", 
    "setIsPersonal", 
    "setIsPostProgressionShown", 
    "setMainText", 
    "setPostProgressionClaimCount", 
    "setSelectedCount", 
    "setTitle", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getAdditionalText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getAvailableCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getBookAddedXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getCanAddMoreBooks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getCanBuyBook

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getHasError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getHasPotentialLoss

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getIntCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getIsPersonal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getIsPostProgressionShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getMainText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getPostProgressionClaimCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getSelectedCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setAdditionalText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setAvailableCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setBookAddedXp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setCanAddMoreBooks

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setCanBuyBook

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setHasError

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setHasPotentialLoss

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setIntCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setIsPersonal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setIsPostProgressionShown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setMainText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setPostProgressionClaimCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setSelectedCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.jsonArgsConverter

- Kind: function
- Signature: (fields=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fields"
    ], 
    "code_flags": 3, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/utils.py", 
    "first_line": 135, 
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

- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._BooksListComponent__fillBookItemModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._onBookMouseEnter (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._onBookSelected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._onBuyBook (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent — INHERITS → gui.impl.lobby.container_views.base.components.ComponentBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._ComponentBase__subscribeToLifecycleEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._ComponentBase__unsubscribeFromLifecycleEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onFocus (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onHidden (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onLoaded (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onReady (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onShown (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._swapShowingStates (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._swapStates (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.refreshView (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.setData (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.context (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.events (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.key (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.parent (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.CrewBookMouseTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.QuickTrainingLostXpTooltip — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.QuickTrainingLostXpTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.QuickTrainingLostXpTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getAdditionalText (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getAvailableCount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getBookAddedXp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getCanAddMoreBooks (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getCanBuyBook (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getHasError (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getHasPotentialLoss (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getIntCD (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getIsPersonal (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getIsPostProgressionShown (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getMainText (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getPostProgressionClaimCount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getSelectedCount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setAdditionalText (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setAvailableCount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setBookAddedXp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setCanAddMoreBooks (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setCanBuyBook (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setHasError (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setHasPotentialLoss (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setIntCD (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setIsPersonal (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setIsPostProgressionShown (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setMainText (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setPostProgressionClaimCount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setSelectedCount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:41Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 81 relationships.
