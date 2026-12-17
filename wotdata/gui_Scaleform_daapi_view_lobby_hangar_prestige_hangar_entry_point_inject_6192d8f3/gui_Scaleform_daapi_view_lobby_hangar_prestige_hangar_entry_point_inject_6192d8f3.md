# gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject runtime API

- Module: gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:51Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IGlobalListener", 
    "InjectComponentAdaptor", 
    "PrestigeHangarEntryPointInject", 
    "PrestigeHangarEntryPointView", 
    "PrestigeProgressInjectMeta", 
    "absolute_import", 
    "nextTick"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor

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

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor", 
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

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor._addInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor", 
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

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor._createInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor", 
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

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor._destroyInjected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor", 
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

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor", 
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

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor._injectView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor._makeInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor", 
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

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor._onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor", 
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

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor", 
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

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor._removeInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor", 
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

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor.getInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor", 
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

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor", 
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

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor", 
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

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor", 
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

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointInject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_createInjectView", 
    "_makeInjectView"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
    "gui.Scaleform.daapi.view.meta.PrestigeProgressInjectMeta.PrestigeProgressInjectMeta", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointInject._createInjectView

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointInject", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointInject._makeInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/prestige_hangar_entry_point_inject.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_PrestigeHangarEntryPointView__itemsCache", 
    "_PrestigeHangarEntryPointView__lobbyContext", 
    "_PrestigeHangarEntryPointView__onCurrentVehicleChanged", 
    "_PrestigeHangarEntryPointView__onServerSettingsChange", 
    "_PrestigeHangarEntryPointView__onShowInfoClick", 
    "_PrestigeHangarEntryPointView__onSyncCompleted", 
    "_PrestigeHangarEntryPointView__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onCurrentVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_hangar_entry_point_view.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_hangar_entry_point_view.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onShowInfoClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_hangar_entry_point_view.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onSyncCompleted

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_hangar_entry_point_view.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_hangar_entry_point_view.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_hangar_entry_point_view.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_hangar_entry_point_view.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView"
}

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeProgressInjectMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.nextTick

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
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

- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor._injectView (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.InjectComponentAdaptor — INHERITS → gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointInject._createInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointInject._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointInject — INHERITS → gui.Scaleform.daapi.view.meta.PrestigeProgressInjectMeta.PrestigeProgressInjectMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointInject — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointInject — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onCurrentVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onServerSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onShowInfoClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onSyncCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__updateModel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView._getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeHangarEntryPointView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.prestige_hangar_entry_point_inject.PrestigeProgressInjectMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:51Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 39 relationships.
