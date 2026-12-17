# gui.Scaleform.framework.managers.containers runtime API

- Module: gui.Scaleform.framework.managers.containers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:41:28Z
- Symbols: 177
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.managers.containers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "CallableDelayer", 
    "ChainItem", 
    "ContainerManager", 
    "ContainerManagerMeta", 
    "DefaultContainer", 
    "Event", 
    "ExternalCriteria", 
    "GlobalScopeController", 
    "IContainerManager", 
    "LAYER_NAMES", 
    "OrderedDict", 
    "POP_UP_CRITERIA", 
    "PopUpContainer", 
    "SingleViewContainer", 
    "UIFrameworkImpl", 
    "VIEW_SEARCH_CRITERIA", 
    "ViewContainer", 
    "ViewKey", 
    "ViewLoadMode", 
    "WindowLayer", 
    "_ChainManager", 
    "_GlobalViewContainer", 
    "_LoadingChain", 
    "_POPUPS_CONTAINERS", 
    "_VIEW_SEARCH_CRITERIA_HANDLERS", 
    "_ViewCollection", 
    "_logger", 
    "absolute_import", 
    "delayUntilParentWindowReady", 
    "findFirst", 
    "iteritems", 
    "itervalues", 
    "listvalues", 
    "logging", 
    "partial", 
    "typing", 
    "weakref"
  ]
}

### gui.Scaleform.framework.managers.containers.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.containers.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.CallableDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_CallableDelayer__removeWrapper", 
    "_CleanupWrapper", 
    "clear", 
    "delayUntilEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.containers.CallableDelayer._CallableDelayer__removeWrapper

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.CallableDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "wrapper"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/callable_delayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.CallableDelayer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.CallableDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/callable_delayer.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.CallableDelayer.delayUntilEvent

- Kind: method
- Signature: (self, event, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.CallableDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "fn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/callable_delayer.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ChainItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "kwargs", 
    "loadParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.containers.ContainerManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ContainerManager__addLoadingView", 
    "_ContainerManager__addViewToCache", 
    "_ContainerManager__onViewLoadInit", 
    "_ContainerManager__onViewLoaded", 
    "_ContainerManager__showAndInitializeView", 
    "_dispose", 
    "clear", 
    "closePopUps", 
    "destroyViews", 
    "getContainer", 
    "getView", 
    "getViewByKey", 
    "getVisibleLayers", 
    "hideContainers", 
    "isContainerShown", 
    "isModalViewsIsExists", 
    "isViewAvailable", 
    "isViewCreated", 
    "isViewInCache", 
    "load", 
    "loadChain", 
    "registerViewContainer", 
    "setVisibleLayers", 
    "showContainers", 
    "unregisterViewContainer"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.ContainerManagerMeta.ContainerManagerMeta", 
    "gui.Scaleform.framework.managers.containers.IContainerManager"
  ]
}

### gui.Scaleform.framework.managers.containers.ContainerManager._ContainerManager__addLoadingView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager._ContainerManager__addViewToCache

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager._ContainerManager__onViewLoadInit

- Kind: method
- Signature: (self, view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1354, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager._ContainerManager__onViewLoaded

- Kind: method
- Signature: (self, pyView, loadParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pyView", 
      "loadParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager._ContainerManager__showAndInitializeView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager.closePopUps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager.destroyViews

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "name"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager.getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager.getView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager.getViewByKey

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager.getVisibleLayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager.hideContainers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layers", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager.isContainerShown

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager.isModalViewsIsExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager.isViewAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager.isViewCreated

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager.isViewInCache

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager.load

- Kind: method
- Signature: (self, loadParams, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadParams"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1012, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager.loadChain

- Kind: method
- Signature: (self, chainItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chainItems"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager.registerViewContainer

- Kind: method
- Signature: (self, layer, uniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "uniqueName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager.setVisibleLayers

- Kind: method
- Signature: (self, layerList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layerList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager.showContainers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layers", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManager.unregisterViewContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "as_bringToFrontS", 
    "as_closePopUpsS", 
    "as_getViewS", 
    "as_getVisibleLayersS", 
    "as_hideContainersS", 
    "as_isContainerShownS", 
    "as_isOnTopS", 
    "as_registerContainerS", 
    "as_setVisibleLayersS", 
    "as_showContainersS", 
    "as_showS", 
    "as_unregisterContainerS", 
    "isModalViewsIsExists"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_bringToFrontS

- Kind: method
- Signature: (self, layer, windowName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "windowName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/ContainerManagerMeta.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_closePopUpsS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/ContainerManagerMeta.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_getViewS

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/ContainerManagerMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_getVisibleLayersS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/ContainerManagerMeta.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_hideContainersS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layers", 
      "time"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/ContainerManagerMeta.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_isContainerShownS

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/ContainerManagerMeta.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_isOnTopS

- Kind: method
- Signature: (self, layer, windowName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "windowName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/ContainerManagerMeta.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_registerContainerS

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/ContainerManagerMeta.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_setVisibleLayersS

- Kind: method
- Signature: (self, layers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/ContainerManagerMeta.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_showContainersS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layers", 
      "time"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/ContainerManagerMeta.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_showS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "x", 
      "y"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/ContainerManagerMeta.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_unregisterContainerS

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/ContainerManagerMeta.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.isModalViewsIsExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/ContainerManagerMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.DefaultContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_onViewCreated", 
    "_setMainView"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.containers.SingleViewContainer"
  ]
}

### gui.Scaleform.framework.managers.containers.DefaultContainer._onViewCreated

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.DefaultContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.DefaultContainer._setMainView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.DefaultContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.Event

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

### gui.Scaleform.framework.managers.containers.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.Event", 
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

### gui.Scaleform.framework.managers.containers.ExternalCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "find"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.containers.ExternalCriteria.find

- Kind: method
- Signature: (self, name, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ExternalCriteria", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "obj"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.GlobalScopeController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_GlobalScopeController__componentRegisteringHandler", 
    "_GlobalScopeController__componentUnRegisteringHandler", 
    "_GlobalScopeController__removeCustomScope", 
    "_dispose", 
    "_handleViewDispose", 
    "_populate", 
    "addView"
  ], 
  "bases": [
    "gui.Scaleform.framework.ScopeControllers.ScopeController"
  ]
}

### gui.Scaleform.framework.managers.containers.GlobalScopeController._GlobalScopeController__componentRegisteringHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.GlobalScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.GlobalScopeController._GlobalScopeController__componentUnRegisteringHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.GlobalScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.GlobalScopeController._GlobalScopeController__removeCustomScope

- Kind: method
- Signature: (self, view, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.GlobalScopeController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "view", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.GlobalScopeController._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.GlobalScopeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.GlobalScopeController._handleViewDispose

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.GlobalScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.GlobalScopeController._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.GlobalScopeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.GlobalScopeController.addView

- Kind: method
- Signature: (self, pyView, addAsGlobal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.GlobalScopeController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pyView", 
      "addAsGlobal"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.IContainerManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "registerViewContainer", 
    "unregisterViewContainer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.containers.IContainerManager.registerViewContainer

- Kind: method
- Signature: (self, layer, uniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.IContainerManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "uniqueName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.IContainerManager.unregisterViewContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.IContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.LAYER_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "DIALOGS", 
    "FOCUS_ORDER", 
    "FULLSCREEN_WINDOWS", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "LAYER_ORDER", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUBVIEW", 
    "SYSTEM_MESSAGES", 
    "TOOL_TIPS", 
    "TOP_SUB_VIEW", 
    "UNDEFINED", 
    "VIEWS", 
    "WAITING", 
    "WINDOWS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.containers.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.Scaleform.framework.managers.containers.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.framework.managers.containers.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.POP_UP_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.containers.PopUpContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.managers.containers.ViewContainer"
  ]
}

### gui.Scaleform.framework.managers.containers.SingleViewContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_addLoadingView", 
    "_addView", 
    "_setMainView", 
    "clear", 
    "getView"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.containers.ViewContainer"
  ]
}

### gui.Scaleform.framework.managers.containers.SingleViewContainer._addLoadingView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.SingleViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.SingleViewContainer._addView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.SingleViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.SingleViewContainer._setMainView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.SingleViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.SingleViewContainer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.SingleViewContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.SingleViewContainer.getView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.SingleViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.UIFrameworkImpl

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

### gui.Scaleform.framework.managers.containers.VIEW_SEARCH_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "VIEW_ALIAS", 
    "VIEW_UNIQUE_NAME"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.framework.managers.containers.VIEW_SEARCH_CRITERIA.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.VIEW_SEARCH_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "_ViewContainer__addViewSubContainers", 
    "_ViewContainer__child", 
    "_ViewContainer__containerManager", 
    "_ViewContainer__findByDictCriteria", 
    "_ViewContainer__findByExCriteria", 
    "_ViewContainer__layer", 
    "_ViewContainer__parentContainer", 
    "_ViewContainer__removeViewSubContainers", 
    "_addLoadingView", 
    "_addLoadingViewEventListeners", 
    "_addView", 
    "_addViewEventListeners", 
    "_loadingViews", 
    "_onLoadingViewDisposed", 
    "_onViewCreated", 
    "_onViewDisposed", 
    "_registerContainer", 
    "_removeLoadingView", 
    "_removeLoadingViewEventListeners", 
    "_removeLoadingViews", 
    "_removeView", 
    "_removeViewEventListeners", 
    "_removeViews", 
    "_unregisterContainer", 
    "_views", 
    "addChildContainer", 
    "addLoadingView", 
    "addView", 
    "clear", 
    "destroy", 
    "findContainer", 
    "findView", 
    "getAllLoadingViews", 
    "getChildContainer", 
    "getLayer", 
    "getParentContainer", 
    "getView", 
    "getViewCount", 
    "isViewCompatible", 
    "removeAllLoadingViews", 
    "removeChildContainer", 
    "removeLoadingSubViews", 
    "removeLoadingView", 
    "removeView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.containers.ViewContainer._ViewContainer__addViewSubContainers

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer._ViewContainer__findByDictCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer._ViewContainer__findByExCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer._ViewContainer__removeViewSubContainers

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer._addLoadingView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer._addLoadingViewEventListeners

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer._addView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer._addViewEventListeners

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer._onLoadingViewDisposed

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer._onViewCreated

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer._onViewDisposed

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer._registerContainer

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer._removeLoadingView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer._removeLoadingViewEventListeners

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer._removeLoadingViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer._removeView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer._removeViewEventListeners

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer._removeViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer._unregisterContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer.addChildContainer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "container", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer.addLoadingView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer.addView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer.findContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer.findView

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer.getAllLoadingViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer.getChildContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer.getLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer.getParentContainer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer.getView

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer.getViewCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isModal"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer.isViewCompatible

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer.removeAllLoadingViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer.removeChildContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer.removeLoadingSubViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer.removeLoadingView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewContainer.removeView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.ViewKey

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

### gui.Scaleform.framework.managers.containers.ViewLoadMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DEFAULT", 
    "PRELOAD"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.framework.managers.containers.WindowLayer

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

### gui.Scaleform.framework.managers.containers._ChainManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addChain", 
    "destroy", 
    "getChainByViewKey", 
    "load", 
    "removeChain"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.containers._ChainManager.addChain

- Kind: method
- Signature: (self, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._ChainManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 858, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._ChainManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._ChainManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 851, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._ChainManager.getChainByViewKey

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._ChainManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._ChainManager.load

- Kind: method
- Signature: (self, chainItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._ChainManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chainItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._ChainManager.removeChain

- Kind: method
- Signature: (self, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._ChainManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._GlobalViewContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_registerContainer", 
    "_unregisterContainer"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.containers.ViewContainer"
  ]
}

### gui.Scaleform.framework.managers.containers._GlobalViewContainer._registerContainer

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._GlobalViewContainer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._GlobalViewContainer._unregisterContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._GlobalViewContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._LoadingChain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_LoadingChain__addViewEventListeners", 
    "_LoadingChain__loadNextView", 
    "_LoadingChain__onViewCreated", 
    "_LoadingChain__onViewDisposed", 
    "_LoadingChain__removeViewEventListeners", 
    "destroy", 
    "getViewByViewKey", 
    "hasIntersectionWith", 
    "isViewInChain", 
    "removeViewByViewKey", 
    "run", 
    "setChainManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.containers._LoadingChain._LoadingChain__addViewEventListeners

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._LoadingChain._LoadingChain__loadNextView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 777, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._LoadingChain._LoadingChain__onViewCreated

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._LoadingChain._LoadingChain__onViewDisposed

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._LoadingChain._LoadingChain__removeViewEventListeners

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._LoadingChain.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._LoadingChain.getViewByViewKey

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._LoadingChain.hasIntersectionWith

- Kind: method
- Signature: (self, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._LoadingChain.isViewInChain

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._LoadingChain.removeViewByViewKey

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._LoadingChain.run

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._LoadingChain.setChainManager

- Kind: method
- Signature: (self, chainManager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chainManager"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._ViewCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_onViewDisposed", 
    "addView", 
    "clear", 
    "destroy", 
    "findViews", 
    "getView", 
    "removeView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.containers._ViewCollection._onViewDisposed

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._ViewCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._ViewCollection.addView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._ViewCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._ViewCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._ViewCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._ViewCollection.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._ViewCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._ViewCollection.findViews

- Kind: method
- Signature: (self, comparator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._ViewCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "comparator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._ViewCollection.getView

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._ViewCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._ViewCollection.removeView

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.containers._ViewCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers._logger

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

### gui.Scaleform.framework.managers.containers.delayUntilParentWindowReady

- Kind: function
- Signature: (delayer, view, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "delayer", 
      "view", 
      "fn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/callable_delayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.framework.managers.containers.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.framework.managers.containers.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.containers.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.framework.managers.containers.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.CallableDelayer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.CallableDelayer._CallableDelayer__removeWrapper (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.CallableDelayer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.CallableDelayer.clear (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.CallableDelayer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.CallableDelayer.delayUntilEvent (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.CallableDelayer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.ChainItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_bringToFrontS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_closePopUpsS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_getViewS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_getVisibleLayersS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_hideContainersS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_isContainerShownS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_isOnTopS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_registerContainerS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_setVisibleLayersS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_showContainersS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_showS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_unregisterContainerS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManagerMeta.isModalViewsIsExists (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager._ContainerManager__addLoadingView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager._ContainerManager__addViewToCache (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager._ContainerManager__onViewLoadInit (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager._ContainerManager__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager._ContainerManager__showAndInitializeView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager._dispose (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager.clear (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager.closePopUps (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager.destroyViews (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager.getContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager.getView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager.getViewByKey (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager.getVisibleLayers (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager.hideContainers (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager.isContainerShown (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager.isModalViewsIsExists (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager.isViewAvailable (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager.isViewCreated (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager.isViewInCache (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager.load (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager.loadChain (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager.registerViewContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager.setVisibleLayers (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager.showContainers (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ContainerManager.unregisterViewContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager — INHERITS → gui.Scaleform.framework.entities.abstract.ContainerManagerMeta.ContainerManagerMeta (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.ContainerManager — INHERITS → gui.Scaleform.framework.managers.containers.IContainerManager (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.DefaultContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.DefaultContainer._onViewCreated (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.DefaultContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.DefaultContainer._setMainView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.DefaultContainer — INHERITS → gui.Scaleform.framework.managers.containers.SingleViewContainer (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.Event — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.Event.clear (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.ExternalCriteria — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ExternalCriteria.find (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ExternalCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.GlobalScopeController — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.GlobalScopeController._GlobalScopeController__componentRegisteringHandler (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.GlobalScopeController — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.GlobalScopeController._GlobalScopeController__componentUnRegisteringHandler (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.GlobalScopeController — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.GlobalScopeController._GlobalScopeController__removeCustomScope (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.GlobalScopeController — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.GlobalScopeController._dispose (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.GlobalScopeController — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.GlobalScopeController._handleViewDispose (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.GlobalScopeController — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.GlobalScopeController._populate (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.GlobalScopeController — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.GlobalScopeController.addView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.GlobalScopeController — INHERITS → gui.Scaleform.framework.ScopeControllers.ScopeController (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.IContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.IContainerManager.registerViewContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.IContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.IContainerManager.unregisterViewContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.IContainerManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.LAYER_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.OrderedDict — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.OrderedDict.clear (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.OrderedDict.copy (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.OrderedDict.fromkeys (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.OrderedDict.items (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.OrderedDict.iteritems (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.OrderedDict.iterkeys (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.OrderedDict.itervalues (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.OrderedDict.keys (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.OrderedDict.move_to_end (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.OrderedDict.pop (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.OrderedDict.popitem (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.OrderedDict.setdefault (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.OrderedDict.update (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.OrderedDict.values (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.POP_UP_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.PopUpContainer — INHERITS → gui.Scaleform.framework.managers.containers.ViewContainer (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.SingleViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.SingleViewContainer._addLoadingView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.SingleViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.SingleViewContainer._addView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.SingleViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.SingleViewContainer._setMainView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.SingleViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.SingleViewContainer.clear (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.SingleViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.SingleViewContainer.getView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.SingleViewContainer — INHERITS → gui.Scaleform.framework.managers.containers.ViewContainer (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.UIFrameworkImpl — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.VIEW_SEARCH_CRITERIA — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.VIEW_SEARCH_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.VIEW_SEARCH_CRITERIA — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer._ViewContainer__addViewSubContainers (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer._ViewContainer__findByDictCriteria (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer._ViewContainer__findByExCriteria (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer._ViewContainer__removeViewSubContainers (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer._addLoadingView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer._addLoadingViewEventListeners (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer._addView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer._addViewEventListeners (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer._onLoadingViewDisposed (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer._onViewCreated (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer._onViewDisposed (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer._registerContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer._removeLoadingView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer._removeLoadingViewEventListeners (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer._removeLoadingViews (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer._removeView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer._removeViewEventListeners (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer._removeViews (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer._unregisterContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer.addChildContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer.addLoadingView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer.addView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer.clear (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer.destroy (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer.findContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer.findView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer.getAllLoadingViews (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer.getChildContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer.getLayer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer.getParentContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer.getView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer.getViewCount (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer.isViewCompatible (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer.removeAllLoadingViews (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer.removeChildContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer.removeLoadingSubViews (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer.removeLoadingView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers.ViewContainer.removeView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.ViewLoadMode — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers._ChainManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._ChainManager.addChain (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ChainManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._ChainManager.destroy (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ChainManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._ChainManager.getChainByViewKey (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ChainManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._ChainManager.load (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ChainManager — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._ChainManager.removeChain (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ChainManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers._GlobalViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._GlobalViewContainer._registerContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._GlobalViewContainer — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._GlobalViewContainer._unregisterContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._GlobalViewContainer — INHERITS → gui.Scaleform.framework.managers.containers.ViewContainer (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers._LoadingChain — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._LoadingChain._LoadingChain__addViewEventListeners (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._LoadingChain._LoadingChain__loadNextView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._LoadingChain._LoadingChain__onViewCreated (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._LoadingChain._LoadingChain__onViewDisposed (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._LoadingChain._LoadingChain__removeViewEventListeners (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._LoadingChain.destroy (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._LoadingChain.getViewByViewKey (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._LoadingChain.hasIntersectionWith (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._LoadingChain.isViewInChain (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._LoadingChain.removeViewByViewKey (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._LoadingChain.run (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._LoadingChain.setChainManager (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers._ViewCollection — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._ViewCollection._onViewDisposed (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ViewCollection — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._ViewCollection.addView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ViewCollection — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._ViewCollection.clear (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ViewCollection — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._ViewCollection.destroy (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ViewCollection — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._ViewCollection.findViews (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ViewCollection — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._ViewCollection.getView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ViewCollection — DECLARES_METHOD → gui.Scaleform.framework.managers.containers._ViewCollection.removeView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ViewCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.framework.managers.containers — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.framework.managers.containers — IMPORTS → typing (Runtime module namespace reference)
- gui.Scaleform.framework.managers.containers — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:41:28Z | runtime_introspection | Read-only REPL inventory: 177 symbols and 176 relationships.
