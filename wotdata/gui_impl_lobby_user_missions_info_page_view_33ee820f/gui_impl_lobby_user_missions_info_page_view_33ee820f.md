# gui.impl.lobby.user_missions.info_page_view runtime API

- Module: gui.impl.lobby.user_missions.info_page_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:04Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.info_page_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "InfoPageModel", 
    "InfoPageView", 
    "ViewComponent", 
    "ViewSettings", 
    "absolute_import", 
    "collectDynamicUmgInfoPagePresenters", 
    "getRerollTimeout", 
    "umgConfigSchema"
  ]
}

### gui.impl.lobby.user_missions.info_page_view.InfoPageModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getIsWeeklySectionAvailable", 
    "getRerollInterval", 
    "getStandardBlockPlugin", 
    "onClose", 
    "setIsWeeklySectionAvailable", 
    "setRerollInterval", 
    "setStandardBlockPlugin"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.user_missions.info_page_view.InfoPageModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.InfoPageModel"
}

### gui.impl.lobby.user_missions.info_page_view.InfoPageModel.getIsWeeklySectionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.InfoPageModel"
}

### gui.impl.lobby.user_missions.info_page_view.InfoPageModel.getRerollInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.InfoPageModel"
}

### gui.impl.lobby.user_missions.info_page_view.InfoPageModel.getStandardBlockPlugin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.InfoPageModel"
}

### gui.impl.lobby.user_missions.info_page_view.InfoPageModel.setIsWeeklySectionAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.InfoPageModel"
}

### gui.impl.lobby.user_missions.info_page_view.InfoPageModel.setRerollInterval

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.InfoPageModel"
}

### gui.impl.lobby.user_missions.info_page_view.InfoPageModel.setStandardBlockPlugin

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.InfoPageModel"
}

### gui.impl.lobby.user_missions.info_page_view.InfoPageView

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
    "_getChildComponents", 
    "_getEvents", 
    "_onLoading", 
    "_onViewClose", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.user_missions.info_page_view.InfoPageView._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.InfoPageView"
}

### gui.impl.lobby.user_missions.info_page_view.InfoPageView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.InfoPageView"
}

### gui.impl.lobby.user_missions.info_page_view.InfoPageView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.InfoPageView"
}

### gui.impl.lobby.user_missions.info_page_view.InfoPageView._onViewClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.InfoPageView"
}

### gui.impl.lobby.user_missions.info_page_view.InfoPageView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.InfoPageView"
}

### gui.impl.lobby.user_missions.info_page_view.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.info_page_view.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewComponent"
}

### gui.impl.lobby.user_missions.info_page_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewComponent"
}

### gui.impl.lobby.user_missions.info_page_view.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewComponent"
}

### gui.impl.lobby.user_missions.info_page_view.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewComponent"
}

### gui.impl.lobby.user_missions.info_page_view.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewComponent"
}

### gui.impl.lobby.user_missions.info_page_view.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewComponent"
}

### gui.impl.lobby.user_missions.info_page_view.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewComponent"
}

### gui.impl.lobby.user_missions.info_page_view.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewComponent"
}

### gui.impl.lobby.user_missions.info_page_view.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewComponent"
}

### gui.impl.lobby.user_missions.info_page_view.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewComponent"
}

### gui.impl.lobby.user_missions.info_page_view.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewComponent"
}

### gui.impl.lobby.user_missions.info_page_view.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewComponent"
}

### gui.impl.lobby.user_missions.info_page_view.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewComponent"
}

### gui.impl.lobby.user_missions.info_page_view.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewComponent"
}

### gui.impl.lobby.user_missions.info_page_view.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewComponent"
}

### gui.impl.lobby.user_missions.info_page_view.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewComponent"
}

### gui.impl.lobby.user_missions.info_page_view.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewComponent"
}

### gui.impl.lobby.user_missions.info_page_view.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewComponent"
}

### gui.impl.lobby.user_missions.info_page_view.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewComponent"
}

### gui.impl.lobby.user_missions.info_page_view.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewComponent"
}

### gui.impl.lobby.user_missions.info_page_view.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewComponent"
}

### gui.impl.lobby.user_missions.info_page_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### gui.impl.lobby.user_missions.info_page_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewSettings"
}

### gui.impl.lobby.user_missions.info_page_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewSettings"
}

### gui.impl.lobby.user_missions.info_page_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewSettings"
}

### gui.impl.lobby.user_missions.info_page_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewSettings"
}

### gui.impl.lobby.user_missions.info_page_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewSettings"
}

### gui.impl.lobby.user_missions.info_page_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.info_page_view.ViewSettings"
}

### gui.impl.lobby.user_missions.info_page_view.collectDynamicUmgInfoPagePresenters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.info_page_view.getRerollTimeout

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.user_missions.info_page_view.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.InfoPageModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.InfoPageModel.getIsWeeklySectionAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.InfoPageModel.getRerollInterval (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.InfoPageModel.getStandardBlockPlugin (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.InfoPageModel.setIsWeeklySectionAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.InfoPageModel.setRerollInterval (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.InfoPageModel.setStandardBlockPlugin (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.InfoPageModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.info_page_view.InfoPageView — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.InfoPageView._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.InfoPageView — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.InfoPageView._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.InfoPageView — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.InfoPageView._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.InfoPageView — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.InfoPageView._onViewClose (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.InfoPageView — DECLARES_PROPERTY → gui.impl.lobby.user_missions.info_page_view.InfoPageView.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.info_page_view.InfoPageView — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.info_page_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.user_missions.info_page_view.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.info_page_view.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.user_missions.info_page_view.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.user_missions.info_page_view.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.info_page_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.info_page_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.info_page_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.user_missions.info_page_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.user_missions.info_page_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.user_missions.info_page_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.user_missions.info_page_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.user_missions.info_page_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.user_missions.info_page_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.user_missions.info_page_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.user_missions.info_page_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.user_missions.info_page_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.user_missions.info_page_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:04Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 43 relationships.
