# gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject runtime API

- Module: gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:10Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CrewPanelInject", 
    "CrewPanelInjectMeta", 
    "IGlobalListener", 
    "InjectComponentAdaptor", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.CrewPanelInject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_makeInjectView", 
    "updateTankmen"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
    "gui.Scaleform.daapi.view.meta.CrewPanelInjectMeta.CrewPanelInjectMeta", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.CrewPanelInject._makeInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.CrewPanelInject"
}

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.CrewPanelInject.updateTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.CrewPanelInject"
}

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.CrewPanelInjectMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.IGlobalListener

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

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor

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

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor._addInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor._createInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor._destroyInjected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor._injectView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor._makeInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor._onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor._removeInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor.getInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.CrewPanelInjectMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.CrewPanelInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.CrewPanelInject._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.CrewPanelInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.CrewPanelInject.updateTankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.CrewPanelInject — INHERITS → gui.Scaleform.daapi.view.meta.CrewPanelInjectMeta.CrewPanelInjectMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.CrewPanelInject — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.CrewPanelInject — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor._injectView (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.crew_panel_inject.InjectComponentAdaptor — INHERITS → gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:10Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 30 relationships.
