# gui.Scaleform.framework.managers runtime API

- Module: gui.Scaleform.framework.managers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:41:26Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.managers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CacheManager", 
    "ContainerManager", 
    "ImageManager", 
    "LoaderManager", 
    "TextManager", 
    "TutorialManager", 
    "absolute_import", 
    "containers", 
    "context_menu", 
    "event_logging", 
    "loaders", 
    "optimization_manager", 
    "view_lifecycle_watcher"
  ]
}

### gui.Scaleform.framework.managers.ContainerManager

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

### gui.Scaleform.framework.managers.ContainerManager._ContainerManager__addLoadingView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager._ContainerManager__addViewToCache

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager._ContainerManager__onViewLoadInit

- Kind: method
- Signature: (self, view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager._ContainerManager__onViewLoaded

- Kind: method
- Signature: (self, pyView, loadParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager._ContainerManager__showAndInitializeView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager.closePopUps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager.destroyViews

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager.getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager.getView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager.getViewByKey

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager.getVisibleLayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager.hideContainers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager.isContainerShown

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager.isModalViewsIsExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager.isViewAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager.isViewCreated

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager.isViewInCache

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager.load

- Kind: method
- Signature: (self, loadParams, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager.loadChain

- Kind: method
- Signature: (self, chainItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager.registerViewContainer

- Kind: method
- Signature: (self, layer, uniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager.setVisibleLayers

- Kind: method
- Signature: (self, layerList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager.showContainers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.ContainerManager.unregisterViewContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ContainerManager", 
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

### gui.Scaleform.framework.managers.LoaderManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_LoaderManager__doLoadGuiImplView", 
    "_LoaderManager__doLoadSFView", 
    "_LoaderManager__guiLoader", 
    "_LoaderManager__handleViewDispose", 
    "_LoaderManager__handleViewLoaded", 
    "_LoaderManager__onWulfViewLoadError", 
    "_LoaderManager__onWulfViewLoaded", 
    "_LoaderManager__tutorialLoader", 
    "_dispose", 
    "cancelLoading", 
    "getViewLoadingItem", 
    "isModalViewLoading", 
    "isViewLoading", 
    "loadView", 
    "viewInitializationError", 
    "viewLoadCanceled", 
    "viewLoadError", 
    "viewLoaded"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta"
  ]
}

### gui.Scaleform.framework.managers.LoaderManager._LoaderManager__doLoadGuiImplView

- Kind: method
- Signature: (self, loadParams, fadeParams, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.LoaderManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "loadParams", 
      "fadeParams"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 578, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.framework.managers.LoaderManager._LoaderManager__doLoadSFView

- Kind: method
- Signature: (self, loadParams, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.LoaderManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadParams"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.framework.managers.LoaderManager._LoaderManager__handleViewDispose

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.LoaderManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.LoaderManager._LoaderManager__handleViewLoaded

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.LoaderManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.LoaderManager._LoaderManager__onWulfViewLoadError

- Kind: method
- Signature: (self, pyEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.LoaderManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.LoaderManager._LoaderManager__onWulfViewLoaded

- Kind: method
- Signature: (self, pyEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.LoaderManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.LoaderManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.LoaderManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.LoaderManager.cancelLoading

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.LoaderManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.LoaderManager.getViewLoadingItem

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.LoaderManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.LoaderManager.isModalViewLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.LoaderManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.LoaderManager.isViewLoading

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.LoaderManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.LoaderManager.loadView

- Kind: method
- Signature: (self, loadParams, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.LoaderManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadParams"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.framework.managers.LoaderManager.viewInitializationError

- Kind: method
- Signature: (self, alias, viewName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.LoaderManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "viewName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.LoaderManager.viewLoadCanceled

- Kind: method
- Signature: (self, alias, viewName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.LoaderManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "viewName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.LoaderManager.viewLoadError

- Kind: method
- Signature: (self, alias, viewName, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.LoaderManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "alias", 
      "viewName", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.LoaderManager.viewLoaded

- Kind: method
- Signature: (self, alias, viewName, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.LoaderManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "alias", 
      "viewName", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 282, 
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

- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager._ContainerManager__addLoadingView (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager._ContainerManager__addViewToCache (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager._ContainerManager__onViewLoadInit (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager._ContainerManager__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager._ContainerManager__showAndInitializeView (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager._dispose (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager.clear (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager.closePopUps (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager.destroyViews (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager.getContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager.getView (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager.getViewByKey (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager.getVisibleLayers (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager.hideContainers (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager.isContainerShown (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager.isModalViewsIsExists (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager.isViewAvailable (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager.isViewCreated (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager.isViewInCache (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager.load (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager.loadChain (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager.registerViewContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager.setVisibleLayers (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager.showContainers (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ContainerManager.unregisterViewContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.ContainerManager — INHERITS → gui.Scaleform.framework.entities.abstract.ContainerManagerMeta.ContainerManagerMeta (Runtime class __bases__)
- gui.Scaleform.framework.managers.ContainerManager — INHERITS → gui.Scaleform.framework.managers.containers.IContainerManager (Runtime class __bases__)
- gui.Scaleform.framework.managers.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.LoaderManager._LoaderManager__doLoadGuiImplView (Runtime class dictionary)
- gui.Scaleform.framework.managers.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.LoaderManager._LoaderManager__doLoadSFView (Runtime class dictionary)
- gui.Scaleform.framework.managers.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.LoaderManager._LoaderManager__handleViewDispose (Runtime class dictionary)
- gui.Scaleform.framework.managers.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.LoaderManager._LoaderManager__handleViewLoaded (Runtime class dictionary)
- gui.Scaleform.framework.managers.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.LoaderManager._LoaderManager__onWulfViewLoadError (Runtime class dictionary)
- gui.Scaleform.framework.managers.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.LoaderManager._LoaderManager__onWulfViewLoaded (Runtime class dictionary)
- gui.Scaleform.framework.managers.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.LoaderManager._dispose (Runtime class dictionary)
- gui.Scaleform.framework.managers.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.LoaderManager.cancelLoading (Runtime class dictionary)
- gui.Scaleform.framework.managers.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.LoaderManager.getViewLoadingItem (Runtime class dictionary)
- gui.Scaleform.framework.managers.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.LoaderManager.isModalViewLoading (Runtime class dictionary)
- gui.Scaleform.framework.managers.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.LoaderManager.isViewLoading (Runtime class dictionary)
- gui.Scaleform.framework.managers.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.LoaderManager.loadView (Runtime class dictionary)
- gui.Scaleform.framework.managers.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.LoaderManager.viewInitializationError (Runtime class dictionary)
- gui.Scaleform.framework.managers.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.LoaderManager.viewLoadCanceled (Runtime class dictionary)
- gui.Scaleform.framework.managers.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.LoaderManager.viewLoadError (Runtime class dictionary)
- gui.Scaleform.framework.managers.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.LoaderManager.viewLoaded (Runtime class dictionary)
- gui.Scaleform.framework.managers.LoaderManager — INHERITS → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta (Runtime class __bases__)
- gui.Scaleform.framework.managers — IMPORTS → gui.Scaleform.framework.managers.CacheManager (Runtime module namespace reference)
- gui.Scaleform.framework.managers — IMPORTS → gui.Scaleform.framework.managers.ImageManager (Runtime module namespace reference)
- gui.Scaleform.framework.managers — IMPORTS → gui.Scaleform.framework.managers.TextManager (Runtime module namespace reference)
- gui.Scaleform.framework.managers — IMPORTS → gui.Scaleform.framework.managers.TutorialManager (Runtime module namespace reference)
- gui.Scaleform.framework.managers — IMPORTS → gui.Scaleform.framework.managers.containers (Runtime module namespace reference)
- gui.Scaleform.framework.managers — IMPORTS → gui.Scaleform.framework.managers.context_menu (Runtime module namespace reference)
- gui.Scaleform.framework.managers — IMPORTS → gui.Scaleform.framework.managers.event_logging (Runtime module namespace reference)
- gui.Scaleform.framework.managers — IMPORTS → gui.Scaleform.framework.managers.loaders (Runtime module namespace reference)
- gui.Scaleform.framework.managers — IMPORTS → gui.Scaleform.framework.managers.optimization_manager (Runtime module namespace reference)
- gui.Scaleform.framework.managers — IMPORTS → gui.Scaleform.framework.managers.view_lifecycle_watcher (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:41:26Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 54 relationships.
