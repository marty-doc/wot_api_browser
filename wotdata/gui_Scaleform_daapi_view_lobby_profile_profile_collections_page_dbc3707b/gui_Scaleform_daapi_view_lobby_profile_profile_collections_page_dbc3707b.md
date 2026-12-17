# gui.Scaleform.daapi.view.lobby.profile.profile_collections_page runtime API

- Module: gui.Scaleform.daapi.view.lobby.profile.profile_collections_page
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:32:55Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CollectionsMainView", 
    "InjectComponentAdaptor", 
    "ProfileCollectionsPage", 
    "absolute_import", 
    "showCollectionsIntro"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_CollectionsMainView__close", 
    "_CollectionsMainView__collectionsSystem", 
    "_CollectionsMainView__fillCollection", 
    "_CollectionsMainView__fillCollections", 
    "_CollectionsMainView__guiLoader", 
    "_CollectionsMainView__isIntroViewOpen", 
    "_CollectionsMainView__onBalanceUpdated", 
    "_CollectionsMainView__onCollectionViewClosed", 
    "_CollectionsMainView__onIntroViewClosed", 
    "_CollectionsMainView__onSettingsChanged", 
    "_CollectionsMainView__openCollection", 
    "_CollectionsMainView__setCompletionShown", 
    "_CollectionsMainView__setIsViewActive", 
    "_CollectionsMainView__setShownNewCollection", 
    "_CollectionsMainView__updateData", 
    "_CollectionsMainView__wasFirstActivation", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoaded", 
    "_onLoading", 
    "activate", 
    "deactivate", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/collection/collections_main_view.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__fillCollection

- Kind: method
- Signature: (self, collectionModel, collectionID, collection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "collectionModel", 
      "collectionID", 
      "collection"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/collection/collections_main_view.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__fillCollections

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__isIntroViewOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/collection/collections_main_view.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__onBalanceUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/collection/collections_main_view.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__onCollectionViewClosed

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/collection/collections_main_view.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__onIntroViewClosed

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/collection/collections_main_view.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__onSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/collection/collections_main_view.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__openCollection

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/collection/collections_main_view.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__setCompletionShown

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/collection/collections_main_view.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__setIsViewActive

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__setShownNewCollection

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/collection/collections_main_view.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__updateData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/collection/collections_main_view.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/collection/collections_main_view.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/collection/collections_main_view.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/collection/collections_main_view.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/collection/collections_main_view.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/collection/collections_main_view.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/collection/collections_main_view.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_InjectComponentAdaptor__gui", 
    "_InjectComponentAdaptor__injected", 
    "_InjectComponentAdaptor__onViewStatusChanged", 
    "_InjectComponentAdaptor__view", 
    "_addInjectContentListeners", 
    "_createInjectView", 
    "_destroyInjected", 
    "_dispose", 
    "_injectView", 
    "_makeInjectView", 
    "_onPopulate", 
    "_populate", 
    "_removeInjectContentListeners", 
    "getInjectView", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor._addInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor._createInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor._destroyInjected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor._injectView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor._makeInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor._onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor._removeInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor.getInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "alias"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.ProfileCollectionsPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createInjectView", 
    "_makeInjectView", 
    "onSectionActivated", 
    "onSectionDeactivated"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.ProfileCollectionsPage._createInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.ProfileCollectionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_collections_page.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.ProfileCollectionsPage._makeInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.ProfileCollectionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_collections_page.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.ProfileCollectionsPage.onSectionActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.ProfileCollectionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_collections_page.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.ProfileCollectionsPage.onSectionDeactivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.ProfileCollectionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_collections_page.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.showCollectionsIntro

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__close (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__fillCollection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__fillCollections (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__isIntroViewOpen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__onBalanceUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__onCollectionViewClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__onIntroViewClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__openCollection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__setCompletionShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__setIsViewActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__setShownNewCollection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._CollectionsMainView__updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._getListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._onLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView.activate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView.deactivate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.CollectionsMainView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor._injectView (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.InjectComponentAdaptor — INHERITS → gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.ProfileCollectionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.ProfileCollectionsPage._createInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.ProfileCollectionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.ProfileCollectionsPage._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.ProfileCollectionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.ProfileCollectionsPage.onSectionActivated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.ProfileCollectionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.ProfileCollectionsPage.onSectionDeactivated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_collections_page.ProfileCollectionsPage — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:32:55Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 42 relationships.
