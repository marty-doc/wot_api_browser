# gui.impl.lobby.premacc.dashboard.parent_control_info_popover runtime API

- Module: gui.impl.lobby.premacc.dashboard.parent_control_info_popover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:07Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IExternalLinksController", 
    "ParentControlInfoPopoverContent", 
    "ParentControlInfoPopoverModel", 
    "PopOverViewImpl", 
    "R", 
    "ViewSettings", 
    "_PARENT_CONTROL_HELP_URL", 
    "adisp_process", 
    "dependency"
  ]
}

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "externalAllowed", 
    "getURL", 
    "open"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController.externalAllowed

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController.getURL

- Kind: method
- Signature: (self, name, params, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "params", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController.open

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ParentControlInfoPopoverContent__links", 
    "_ParentControlInfoPopoverContent__onLinkClicked", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent._ParentControlInfoPopoverContent__onLinkClicked

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent", 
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

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/premacc/dashboard/parent_control_info_popover.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/premacc/dashboard/parent_control_info_popover.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent"
}

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_initialize", 
    "onLinkClicked"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/dashboard/parent_control_info_popover_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.PopOverViewImpl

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
    "isCloseBtnVisible"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.PopOverViewImpl.isCloseBtnVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.PopOverViewImpl"
}

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings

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

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings", 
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

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings"
}

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings"
}

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings"
}

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings"
}

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings"
}

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover._PARENT_CONTROL_HELP_URL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.adisp_process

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController — DECLARES_METHOD → gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController.externalAllowed (Runtime class dictionary)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController — DECLARES_METHOD → gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController.getURL (Runtime class dictionary)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController — DECLARES_METHOD → gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController.open (Runtime class dictionary)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent — DECLARES_METHOD → gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent._ParentControlInfoPopoverContent__onLinkClicked (Runtime class dictionary)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent — DECLARES_METHOD → gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent._finalize (Runtime class dictionary)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent — DECLARES_METHOD → gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent._initialize (Runtime class dictionary)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent — DECLARES_PROPERTY → gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent — INHERITS → gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverModel — DECLARES_METHOD → gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverModel._initialize (Runtime class dictionary)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.PopOverViewImpl — DECLARES_PROPERTY → gui.impl.lobby.premacc.dashboard.parent_control_info_popover.PopOverViewImpl.isCloseBtnVisible (Runtime property descriptor)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.PopOverViewImpl — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings — DECLARES_METHOD → gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:07Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 21 relationships.
