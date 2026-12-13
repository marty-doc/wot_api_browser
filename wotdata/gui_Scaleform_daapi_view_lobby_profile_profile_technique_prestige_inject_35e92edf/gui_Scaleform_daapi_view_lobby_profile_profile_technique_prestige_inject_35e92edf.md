# gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects runtime API

- Module: gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:31Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CommonPrestigeInject", 
    "IGlobalListener", 
    "InjectComponentAdaptor", 
    "PrestigeProfileTechniqueEmblemView", 
    "PrestigeProfileTechniqueView", 
    "ProfileTechniquePrestigeEmblemInject", 
    "ProfileTechniquePrestigeInject", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_makeInjectView", 
    "setDatabaseID", 
    "setSelectedVehicleIntCD"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject._makeInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject.setDatabaseID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject.setSelectedVehicleIntCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._addInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._createInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._destroyInjected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._injectView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._makeInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._removeInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor.getInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createViewSettings", 
    "_updateModel", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView._createViewSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView._updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createViewSettings", 
    "_updateModel", 
    "createToolTipContent", 
    "setDatabaseID", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView._createViewSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView._updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView.setDatabaseID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeEmblemInject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_makeInjectView"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeEmblemInject._makeInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeEmblemInject"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeInject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_makeInjectView"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeInject._makeInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeInject"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject.setDatabaseID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject.setSelectedVehicleIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._injectView (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor — INHERITS → gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView._createViewSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView._updateModel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView — INHERITS → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView._createViewSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView._updateModel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView.createToolTipContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView.setDatabaseID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView — INHERITS → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeEmblemInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeEmblemInject._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeEmblemInject — INHERITS → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeInject._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeInject — INHERITS → gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:31Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 43 relationships.
