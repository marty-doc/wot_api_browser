# gui.Scaleform.framework.entities.view_impl_adaptor runtime API

- Module: gui.Scaleform.framework.entities.view_impl_adaptor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:41:24Z
- Symbols: 137
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.entities.view_impl_adaptor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "DisposableEntity", 
    "EntityState", 
    "ScopeTemplates", 
    "SoftException", 
    "UIFrameworkImpl", 
    "ViewFlags", 
    "ViewImplAdaptor", 
    "ViewInterface", 
    "ViewKey", 
    "Window", 
    "WindowSettings", 
    "WindowStatus", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "typing"
  ]
}

### gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_DisposableEntity__changeStateTo", 
    "_DisposableEntity__invalidatePostponedState", 
    "_destroy", 
    "_dispose", 
    "_invalidate", 
    "_needToBeDisposed", 
    "_populate", 
    "create", 
    "destroy", 
    "getState", 
    "isCreated", 
    "isDisposed", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity._DisposableEntity__changeStateTo

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity._DisposableEntity__invalidatePostponedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity._invalidate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity._needToBeDisposed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity.isCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity.isDisposed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity.validate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.EntityState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CREATED", 
    "CREATING", 
    "DISPOSED", 
    "DISPOSING", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.entities.view_impl_adaptor.SoftException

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

### gui.Scaleform.framework.entities.view_impl_adaptor.UIFrameworkImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GUI_IMPL", 
    "SCALEFORM", 
    "UNDEFINED", 
    "WULF_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewFlags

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

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewFlags", 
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

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_ViewImplAdaptor__key", 
    "_ViewImplAdaptor__layer", 
    "_ViewImplAdaptor__loadID", 
    "_ViewImplAdaptor__onStatusChanged", 
    "_ViewImplAdaptor__scope", 
    "_ViewImplAdaptor__startToLoad", 
    "_ViewImplAdaptor__window", 
    "_destroy", 
    "alias", 
    "destroy", 
    "getAlias", 
    "getCurrentScope", 
    "getParentWindow", 
    "getSubContainersSettings", 
    "getUniqueName", 
    "isLoaded", 
    "isViewModal", 
    "isWindowValid", 
    "key", 
    "layer", 
    "loadView", 
    "setAlias", 
    "setCurrentScope", 
    "setUniqueName", 
    "setView", 
    "settings", 
    "soundManager", 
    "uiImpl", 
    "uniqueName", 
    "view", 
    "viewScope"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity", 
    "gui.Scaleform.framework.entities.view_interface.ViewInterface"
  ]
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor._ViewImplAdaptor__onStatusChanged

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_impl_adaptor.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor._ViewImplAdaptor__startToLoad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_impl_adaptor.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_impl_adaptor.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_impl_adaptor.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_impl_adaptor.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.getCurrentScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_impl_adaptor.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_impl_adaptor.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.getSubContainersSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_impl_adaptor.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.getUniqueName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_impl_adaptor.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.isLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_impl_adaptor.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.isViewModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_impl_adaptor.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.isWindowValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_impl_adaptor.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.loadView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_impl_adaptor.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.setAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_impl_adaptor.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.setCurrentScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_impl_adaptor.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.setUniqueName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_impl_adaptor.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.setView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "view", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_impl_adaptor.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.view

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.viewScope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "alias", 
    "getAlias", 
    "getCurrentScope", 
    "getSubContainersSettings", 
    "getUniqueName", 
    "isViewModal", 
    "key", 
    "layer", 
    "setAlias", 
    "setCurrentScope", 
    "setUniqueName", 
    "settings", 
    "soundManager", 
    "uiImpl", 
    "uniqueName", 
    "viewScope"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_interface.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.getCurrentScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_interface.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.getSubContainersSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_interface.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.getUniqueName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_interface.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.isViewModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_interface.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.setAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_interface.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.setCurrentScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_interface.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.setUniqueName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/view_interface.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.viewScope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.ViewKey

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

### gui.Scaleform.framework.entities.view_impl_adaptor.Window

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "_Window__attachToContent", 
    "_Window__attachToDecorator", 
    "_Window__detachFromContent", 
    "_Window__detachFromDecorator", 
    "_Window__em", 
    "_Window__isFocused", 
    "_Window__isReady", 
    "_Window__isShown", 
    "_Window__onContentStatusChanged", 
    "_Window__onDecoratorStatusChanged", 
    "_Window__showingStatus", 
    "_Window__windowStatus", 
    "_cFini", 
    "_cFocusChanged", 
    "_cInit", 
    "_cPositionChanged", 
    "_cReady", 
    "_cResized", 
    "_cShowingStatusChanged", 
    "_cWindowStatusChanged", 
    "_finalize", 
    "_getDecoratorViewModel", 
    "_initialize", 
    "_onContentReady", 
    "_onContentReleased", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onFocus", 
    "_onHidden", 
    "_onReady", 
    "_onShown", 
    "_swapShowingStates", 
    "canBeClosed", 
    "checkWindowFlags", 
    "content", 
    "decorator", 
    "destroy", 
    "getName", 
    "globalPosition", 
    "hide", 
    "isFocused", 
    "isHidden", 
    "isModal", 
    "isReady", 
    "layer", 
    "load", 
    "modalityFlag", 
    "onFocusChanged", 
    "onPositionChanged", 
    "onReady", 
    "onShowingStatusChanged", 
    "onSizeChanged", 
    "onStatusChanged", 
    "parent", 
    "position", 
    "reload", 
    "resetLayer", 
    "setContent", 
    "setDecorator", 
    "setLayer", 
    "setParent", 
    "show", 
    "showingStatus", 
    "size", 
    "stateFlag", 
    "tryFocus", 
    "typeFlag", 
    "uniqueID", 
    "windowFlags", 
    "windowStatus"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._Window__attachToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._Window__attachToDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._Window__detachFromContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._Window__detachFromDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._Window__onContentStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._Window__onDecoratorStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._cFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._cFocusChanged

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._cInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._cPositionChanged

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "y"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._cReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._cResized

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._cShowingStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._cWindowStatusChanged

- Kind: method
- Signature: (self, _, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._getDecoratorViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._onContentReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._onContentReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.checkWindowFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.decorator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.globalPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.hide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.isModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.modalityFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.resetLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.setContent

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.setDecorator

- Kind: method
- Signature: (self, decorator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "decorator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.setLayer

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.setParent

- Kind: method
- Signature: (self, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focus"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.stateFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.tryFocus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.typeFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.windowFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.Window.windowStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.Window"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_WindowSettings__proxy", 
    "areaID", 
    "clear", 
    "content", 
    "decorator", 
    "flags", 
    "layer", 
    "name", 
    "ownerViewID", 
    "parent", 
    "proxy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings.decorator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings.ownerViewID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings"
}

### gui.Scaleform.framework.entities.view_impl_adaptor.WindowStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.framework.entities.view_impl_adaptor._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity._DisposableEntity__changeStateTo (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity._DisposableEntity__invalidatePostponedState (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity._destroy (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity._dispose (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity._invalidate (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity._needToBeDisposed (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity._populate (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity.create (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity.destroy (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity.getState (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity.isCreated (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity.isDisposed (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity.validate (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.DisposableEntity — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.view_impl_adaptor.EntityState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.view_impl_adaptor.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.framework.entities.view_impl_adaptor.UIFrameworkImpl — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewFlags — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewFlags.getViewType (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor._ViewImplAdaptor__onStatusChanged (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor._ViewImplAdaptor__startToLoad (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor._destroy (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.destroy (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.getAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.getCurrentScope (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.getParentWindow (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.getSubContainersSettings (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.getUniqueName (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.isLoaded (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.isViewModal (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.isWindowValid (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.loadView (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.setAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.setCurrentScope (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.setUniqueName (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.setView (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.alias (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.key (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.layer (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.settings (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.soundManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.uiImpl (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.uniqueName (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.view (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor.viewScope (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — INHERITS → gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewImplAdaptor — INHERITS → gui.Scaleform.framework.entities.view_interface.ViewInterface (Runtime class __bases__)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.getAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.getCurrentScope (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.getSubContainersSettings (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.getUniqueName (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.isViewModal (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.setAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.setCurrentScope (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.setUniqueName (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.alias (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.key (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.layer (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.settings (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.soundManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.uiImpl (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.uniqueName (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface.viewScope (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewInterface — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.view_impl_adaptor.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings.clear (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings.areaID (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings.content (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings.decorator (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings.flags (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings.layer (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings.name (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings.ownerViewID (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings.parent (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings.proxy (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.WindowSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.view_impl_adaptor.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._Window__attachToContent (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._Window__attachToDecorator (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._Window__detachFromContent (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._Window__detachFromDecorator (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._Window__onContentStatusChanged (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._cFini (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._cFocusChanged (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._cInit (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._cPositionChanged (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._cReady (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._cResized (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._cShowingStatusChanged (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._cWindowStatusChanged (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._finalize (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._getDecoratorViewModel (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._initialize (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._onContentReady (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._onContentReleased (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._onDecoratorReady (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._onDecoratorReleased (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._onFocus (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._onHidden (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._onReady (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._onShown (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window._swapShowingStates (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window.canBeClosed (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window.checkWindowFlags (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window.destroy (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window.getName (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window.hide (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window.isHidden (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window.isModal (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window.load (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window.reload (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window.resetLayer (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window.setContent (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window.setDecorator (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window.setLayer (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window.setParent (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window.show (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_METHOD → gui.Scaleform.framework.entities.view_impl_adaptor.Window.tryFocus (Runtime class dictionary)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.Window.content (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.Window.decorator (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.Window.globalPosition (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.Window.isFocused (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.Window.isReady (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.Window.layer (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.Window.modalityFlag (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.Window.parent (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.Window.position (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.Window.showingStatus (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.Window.size (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.Window.stateFlag (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.Window.typeFlag (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.Window.uniqueID (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.Window.windowFlags (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — DECLARES_PROPERTY → gui.Scaleform.framework.entities.view_impl_adaptor.Window.windowStatus (Runtime property descriptor)
- gui.Scaleform.framework.entities.view_impl_adaptor.Window — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.Scaleform.framework.entities.view_impl_adaptor — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.framework.entities.view_impl_adaptor — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.framework.entities.view_impl_adaptor — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.Scaleform.framework.entities.view_impl_adaptor — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.framework.entities.view_impl_adaptor — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:41:24Z | runtime_introspection | Read-only REPL inventory: 137 symbols and 141 relationships.
