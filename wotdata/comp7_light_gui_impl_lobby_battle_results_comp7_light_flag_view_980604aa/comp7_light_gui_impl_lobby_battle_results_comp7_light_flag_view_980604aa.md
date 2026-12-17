# comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view runtime API

- Module: comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:03Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Comp7LightFlagView", 
    "Comp7LightFlagViewModel", 
    "Comp7LightFlagWindow", 
    "FlagView", 
    "R", 
    "WindowFlags", 
    "WindowImpl", 
    "_TEXTURE_PATH", 
    "absolute_import"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_VIEW_MODEL", 
    "_VIEW_SETTINGS_LAYOUT_ID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getLsmStateClass", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.flag_view.FlagView"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagView._getLsmStateClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/comp7_light_flag_view.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagView"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getIsLeave", 
    "setIsLeave"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.flag.flag_view_model.FlagViewModel"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/battle_results/comp7_light_flag_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagViewModel.getIsLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/battle_results/comp7_light_flag_view_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagViewModel.setIsLeave

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/battle_results/comp7_light_flag_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagWindow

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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_VIEW_MODEL", 
    "_VIEW_SETTINGS_LAYOUT_ID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getLsmStateClass", 
    "_onLoading", 
    "getRouterModel", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/flag_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView._getLsmStateClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/flag_view.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/flag_view.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/flag_view.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowFlags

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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl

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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl", 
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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl", 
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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl", 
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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl", 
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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl", 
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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl", 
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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl", 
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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view._TEXTURE_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagViewModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagViewModel.getIsLeave (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagViewModel.setIsLeave (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagViewModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_results.flag.flag_view_model.FlagViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagView — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagView._getLsmStateClass (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagView.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagView — INHERITS → gui.impl.lobby.battle_results.flag_view.FlagView (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.Comp7LightFlagWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView._getLsmStateClass (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView.getRouterModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.FlagView — INHERITS → gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl._onClosed (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl._onMinimize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl.cascade (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl.center (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl.move (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl.area (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl.windowModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_flag_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:03Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 26 relationships.
