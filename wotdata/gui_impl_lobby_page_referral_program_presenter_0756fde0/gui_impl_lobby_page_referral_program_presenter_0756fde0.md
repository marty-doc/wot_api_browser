# gui.impl.lobby.page.referral_program_presenter runtime API

- Module: gui.impl.lobby.page.referral_program_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:28Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### gui.impl.lobby.page.referral_program_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "IReferralProgramController", 
    "ReferralProgramEvent", 
    "ReferralProgramModel", 
    "ReferralProgramPresenter", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "g_eventBus"
  ]
}

### gui.impl.lobby.page.referral_program_presenter.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.page.referral_program_presenter.IReferralProgramController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getBubbleCount", 
    "isEnabled", 
    "isFirstIndication", 
    "isNewReferralSeason", 
    "onReferralProgramUpdated", 
    "onReferralStateChanged", 
    "setReferralHardDisabled", 
    "updateBubble"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.page.referral_program_presenter.IReferralProgramController.getBubbleCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.IReferralProgramController"
}

### gui.impl.lobby.page.referral_program_presenter.IReferralProgramController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.IReferralProgramController"
}

### gui.impl.lobby.page.referral_program_presenter.IReferralProgramController.isFirstIndication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.IReferralProgramController"
}

### gui.impl.lobby.page.referral_program_presenter.IReferralProgramController.isNewReferralSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.IReferralProgramController"
}

### gui.impl.lobby.page.referral_program_presenter.IReferralProgramController.setReferralHardDisabled

- Kind: method
- Signature: (self, isDisabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.IReferralProgramController"
}

### gui.impl.lobby.page.referral_program_presenter.IReferralProgramController.updateBubble

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.IReferralProgramController"
}

### gui.impl.lobby.page.referral_program_presenter.ReferralProgramEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DISABLE_REFERRAL_PROGRAM", 
    "REFERRAL_PROGRAM_ACTIVATED", 
    "REFERRAL_PROGRAM_DEACTIVATED", 
    "SHOW_REFERRAL_PROGRAM_WINDOW"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getBubbleCount", 
    "getEnabled", 
    "getFirstIndication", 
    "getNewReferralSeason", 
    "onClick", 
    "setBubbleCount", 
    "setEnabled", 
    "setFirstIndication", 
    "setNewReferralSeason"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel"
}

### gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel.getBubbleCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel"
}

### gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel.getEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel"
}

### gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel.getFirstIndication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel"
}

### gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel.getNewReferralSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel"
}

### gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel.setBubbleCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel"
}

### gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel"
}

### gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel.setFirstIndication

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel"
}

### gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel.setNewReferralSeason

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel"
}

### gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_ReferralProgramPresenter__onClick", 
    "_ReferralProgramPresenter__onReferralStateChanged", 
    "_ReferralProgramPresenter__referralCtrl", 
    "_ReferralProgramPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter._ReferralProgramPresenter__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter"
}

### gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter._ReferralProgramPresenter__onReferralStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter"
}

### gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter._ReferralProgramPresenter__updateModel

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter"
}

### gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter"
}

### gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter"
}

### gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter"
}

### gui.impl.lobby.page.referral_program_presenter.ViewComponent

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

### gui.impl.lobby.page.referral_program_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ViewComponent"
}

### gui.impl.lobby.page.referral_program_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ViewComponent"
}

### gui.impl.lobby.page.referral_program_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ViewComponent"
}

### gui.impl.lobby.page.referral_program_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ViewComponent"
}

### gui.impl.lobby.page.referral_program_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ViewComponent"
}

### gui.impl.lobby.page.referral_program_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ViewComponent"
}

### gui.impl.lobby.page.referral_program_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ViewComponent"
}

### gui.impl.lobby.page.referral_program_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ViewComponent"
}

### gui.impl.lobby.page.referral_program_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ViewComponent"
}

### gui.impl.lobby.page.referral_program_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ViewComponent"
}

### gui.impl.lobby.page.referral_program_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ViewComponent"
}

### gui.impl.lobby.page.referral_program_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ViewComponent"
}

### gui.impl.lobby.page.referral_program_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ViewComponent"
}

### gui.impl.lobby.page.referral_program_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ViewComponent"
}

### gui.impl.lobby.page.referral_program_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ViewComponent"
}

### gui.impl.lobby.page.referral_program_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ViewComponent"
}

### gui.impl.lobby.page.referral_program_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ViewComponent"
}

### gui.impl.lobby.page.referral_program_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ViewComponent"
}

### gui.impl.lobby.page.referral_program_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ViewComponent"
}

### gui.impl.lobby.page.referral_program_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ViewComponent"
}

### gui.impl.lobby.page.referral_program_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.referral_program_presenter.ViewComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.page.referral_program_presenter.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.referral_program_presenter.IReferralProgramController — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.IReferralProgramController.getBubbleCount (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.IReferralProgramController — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.IReferralProgramController.isFirstIndication (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.IReferralProgramController — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.IReferralProgramController.setReferralHardDisabled (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.IReferralProgramController — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.IReferralProgramController.updateBubble (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.IReferralProgramController — DECLARES_PROPERTY → gui.impl.lobby.page.referral_program_presenter.IReferralProgramController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.page.referral_program_presenter.IReferralProgramController — DECLARES_PROPERTY → gui.impl.lobby.page.referral_program_presenter.IReferralProgramController.isNewReferralSeason (Runtime property descriptor)
- gui.impl.lobby.page.referral_program_presenter.IReferralProgramController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.page.referral_program_presenter.ReferralProgramEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel.getBubbleCount (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel.getEnabled (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel.getFirstIndication (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel.getNewReferralSeason (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel.setBubbleCount (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel.setFirstIndication (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel.setNewReferralSeason (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ReferralProgramModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter._ReferralProgramPresenter__onClick (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter._ReferralProgramPresenter__onReferralStateChanged (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter._ReferralProgramPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter — DECLARES_PROPERTY → gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.referral_program_presenter.ReferralProgramPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.referral_program_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.referral_program_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.referral_program_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.referral_program_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.referral_program_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.referral_program_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.referral_program_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.referral_program_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:00:52Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 49 relationships.
