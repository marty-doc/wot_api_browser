# gui.impl.lobby.pet_system.fullscreen_event_view runtime API

- Module: gui.impl.lobby.pet_system.fullscreen_event_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:51Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### gui.impl.lobby.pet_system.fullscreen_event_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FullscreenEventView", 
    "FullscreenEventViewModel", 
    "FullscreenEventViewWindow", 
    "PetEvent", 
    "R", 
    "WindowFlags", 
    "WindowImpl"
  ]
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_updateData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.pet_system.event_view.PetEvent"
  ]
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/fullscreen_event_view.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView._updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/fullscreen_event_view.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getEventId", 
    "getRewards", 
    "getRewardsType", 
    "onClose", 
    "setEventId", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/fullscreen_event_view_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel.getEventId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/fullscreen_event_view_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/fullscreen_event_view_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/fullscreen_event_view_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel.setEventId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/fullscreen_event_view_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/fullscreen_event_view_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_PetEvent__getRewards", 
    "_PetEvent__lobbyContext", 
    "_PetEvent__petController", 
    "_PetEvent__pushCreditsNotification", 
    "_PetEvent__pushGoodieNotification", 
    "_PetEvent__pushItemNotification", 
    "_PetEvent__systemMessages", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onClose", 
    "_onLoading", 
    "_onServerSettingsChanged", 
    "_pushRewardNotification", 
    "_updateData", 
    "_updateRewards", 
    "createToolTip", 
    "getTooltipData"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._PetEvent__getRewards

- Kind: method
- Signature: (rewardsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rewardsData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._PetEvent__pushCreditsNotification

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._PetEvent__pushGoodieNotification

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._PetEvent__pushItemNotification

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._pushRewardNotification

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewards"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._updateRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.fullscreen_event_view.WindowFlags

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

### gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl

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

### gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl", 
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

### gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl", 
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

### gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl", 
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

### gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl", 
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

### gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl", 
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

### gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl", 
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

### gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl", 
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

### gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel.getEventId (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel.setEventId (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView._getEvents (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView._updateData (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView — DECLARES_PROPERTY → gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView.viewModel (Runtime property descriptor)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView — INHERITS → gui.impl.lobby.pet_system.event_view.PetEvent (Runtime class __bases__)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._PetEvent__getRewards (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._PetEvent__pushCreditsNotification (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._PetEvent__pushGoodieNotification (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._PetEvent__pushItemNotification (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._getEvents (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._onClose (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._pushRewardNotification (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._updateData (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._updateRewards (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent.createToolTip (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.pet_system.fullscreen_event_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:51Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 37 relationships.
