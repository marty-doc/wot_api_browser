# tutorial.gui.controller runtime API

- Module: tutorial.gui.controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:01Z
- Symbols: 94
- Resources: 0

## Runtime symbols

### tutorial.gui.controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ComponentDescr", 
    "EVENT_BUS_SCOPE", 
    "GuiController", 
    "GuiType", 
    "IGuiController", 
    "IGuiImpl", 
    "R", 
    "SoftException", 
    "TUTORIAL_TRIGGER_TYPES", 
    "_COMPONENT_PROPERTY_EFFECTS", 
    "_ComponentViewBinding", 
    "_EFFECT_TYPES", 
    "_Event", 
    "_R_VIEWS_PREFIX", 
    "_TRIGGER_TYPES", 
    "_getComponentDescr", 
    "_getViewFilter", 
    "_isRView", 
    "_logger", 
    "_parseRView", 
    "absolute_import", 
    "events", 
    "g_eventBus", 
    "gui_config", 
    "lfilter", 
    "logging", 
    "partial", 
    "reduce", 
    "typing", 
    "viewitems"
  ]
}

### tutorial.gui.controller.ComponentDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ComponentDescr(ID, viewType, viewId, path)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ID", 
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "path", 
    "viewId", 
    "viewType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### tutorial.gui.controller.ComponentDescr.ID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.controller.ComponentDescr"
}

### tutorial.gui.controller.ComponentDescr._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.ComponentDescr"
}

### tutorial.gui.controller.ComponentDescr._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ComponentDescr object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.ComponentDescr"
}

### tutorial.gui.controller.ComponentDescr._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ComponentDescr object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.ComponentDescr"
}

### tutorial.gui.controller.ComponentDescr.path

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.controller.ComponentDescr"
}

### tutorial.gui.controller.ComponentDescr.viewId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.controller.ComponentDescr"
}

### tutorial.gui.controller.ComponentDescr.viewType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.controller.ComponentDescr"
}

### tutorial.gui.controller.EVENT_BUS_SCOPE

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

### tutorial.gui.controller.GuiController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "_GuiController__addImplsListeners", 
    "_GuiController__descriptions", 
    "_GuiController__doHideEffect", 
    "_GuiController__doSetComponentProps", 
    "_GuiController__doShowEffect", 
    "_GuiController__getClientTrigger", 
    "_GuiController__getComponentViewID", 
    "_GuiController__guiImpls", 
    "_GuiController__hintsWithClientTriggers", 
    "_GuiController__onComponentDisposed", 
    "_GuiController__onComponentFound", 
    "_GuiController__onComponentFoundHandlers", 
    "_GuiController__onEffectCompleted", 
    "_GuiController__onGuiInited", 
    "_GuiController__onTriggerActivated", 
    "_GuiController__removeImplsListeners", 
    "_GuiController__setDescriptions", 
    "_GuiController__setEnabled", 
    "_GuiController__setTriggers", 
    "_GuiController__tryToSetupGui", 
    "_componentProps", 
    "_componentViewBindings", 
    "_components", 
    "_config", 
    "_getGui", 
    "_isEnabled", 
    "_pendingComponentAnimations", 
    "_validate", 
    "clear", 
    "clearTriggers", 
    "closeInteractiveHint", 
    "fini", 
    "getFoundComponentsIDs", 
    "getViewTutorialID", 
    "init", 
    "playComponentAnimation", 
    "setComponentProps", 
    "setCriteria", 
    "setHintsWithClientTriggers", 
    "setTriggers", 
    "setViewCriteria", 
    "setup", 
    "setupViewContextHints", 
    "showInteractiveHint", 
    "stopComponentAnimation"
  ], 
  "bases": [
    "skeletons.tutorial.IGuiController"
  ]
}

### tutorial.gui.controller.GuiController._GuiController__addImplsListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController._GuiController__doHideEffect

- Kind: method
- Signature: (self, componentID, effectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController._GuiController__doSetComponentProps

- Kind: method
- Signature: (self, componentID, props)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController._GuiController__doShowEffect

- Kind: method
- Signature: (self, componentID, effectType, effectData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController._GuiController__getClientTrigger

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController._GuiController__getComponentViewID

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController._GuiController__onComponentDisposed

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController._GuiController__onComponentFound

- Kind: method
- Signature: (self, gui, componentID, viewTutorialID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController._GuiController__onEffectCompleted

- Kind: method
- Signature: (self, componentID, effectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController._GuiController__onGuiInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController._GuiController__onTriggerActivated

- Kind: method
- Signature: (self, componentID, triggerType, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController._GuiController__removeImplsListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController._GuiController__setDescriptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController._GuiController__setEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController._GuiController__setTriggers

- Kind: method
- Signature: (self, componentID, triggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController._GuiController__tryToSetupGui

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController._getGui

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController._validate

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController.clearTriggers

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController.closeInteractiveHint

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController.getFoundComponentsIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController.getViewTutorialID

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController.init

- Kind: method
- Signature: (self, guiProviders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController.playComponentAnimation

- Kind: method
- Signature: (self, componentID, animType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController.setComponentProps

- Kind: method
- Signature: (self, componentID, props)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController.setCriteria

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController.setHintsWithClientTriggers

- Kind: method
- Signature: (self, clientTriggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController.setTriggers

- Kind: method
- Signature: (self, componentID, triggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController.setViewCriteria

- Kind: method
- Signature: (self, componentID, viewUniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController.setup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController.setupViewContextHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController.showInteractiveHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiController.stopComponentAnimation

- Kind: method
- Signature: (self, componentID, animType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.GuiController"
}

### tutorial.gui.controller.GuiType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "SCALEFORM", 
    "UNDEFINED", 
    "WULF", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### tutorial.gui.controller.IGuiController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "clear", 
    "clearTriggers", 
    "closeInteractiveHint", 
    "fini", 
    "getFoundComponentsIDs", 
    "getViewTutorialID", 
    "init", 
    "playComponentAnimation", 
    "setComponentProps", 
    "setCriteria", 
    "setHintsWithClientTriggers", 
    "setTriggers", 
    "setViewCriteria", 
    "setup", 
    "setupViewContextHints", 
    "showInteractiveHint", 
    "stopComponentAnimation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.controller.IGuiController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

### tutorial.gui.controller.IGuiController.clearTriggers

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

### tutorial.gui.controller.IGuiController.closeInteractiveHint

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

### tutorial.gui.controller.IGuiController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

### tutorial.gui.controller.IGuiController.getFoundComponentsIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

### tutorial.gui.controller.IGuiController.getViewTutorialID

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

### tutorial.gui.controller.IGuiController.init

- Kind: method
- Signature: (self, guiProviders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

### tutorial.gui.controller.IGuiController.playComponentAnimation

- Kind: method
- Signature: (self, componentID, animType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

### tutorial.gui.controller.IGuiController.setComponentProps

- Kind: method
- Signature: (self, componentID, props)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

### tutorial.gui.controller.IGuiController.setCriteria

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

### tutorial.gui.controller.IGuiController.setHintsWithClientTriggers

- Kind: method
- Signature: (self, clientTriggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

### tutorial.gui.controller.IGuiController.setTriggers

- Kind: method
- Signature: (self, componentID, triggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

### tutorial.gui.controller.IGuiController.setViewCriteria

- Kind: method
- Signature: (self, componentID, viewUniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

### tutorial.gui.controller.IGuiController.setup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

### tutorial.gui.controller.IGuiController.setupViewContextHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

### tutorial.gui.controller.IGuiController.showInteractiveHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

### tutorial.gui.controller.IGuiController.stopComponentAnimation

- Kind: method
- Signature: (self, componentID, animType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

### tutorial.gui.controller.IGuiImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "clear", 
    "fini", 
    "hideEffect", 
    "isInited", 
    "setCriteria", 
    "setDescriptions", 
    "setSystemEnabled", 
    "setTriggers", 
    "setViewCriteria", 
    "showEffect", 
    "supportedViewTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.controller.IGuiImpl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiImpl"
}

### tutorial.gui.controller.IGuiImpl.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiImpl"
}

### tutorial.gui.controller.IGuiImpl.hideEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiImpl"
}

### tutorial.gui.controller.IGuiImpl.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiImpl"
}

### tutorial.gui.controller.IGuiImpl.setCriteria

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiImpl"
}

### tutorial.gui.controller.IGuiImpl.setDescriptions

- Kind: method
- Signature: (self, descriptions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiImpl"
}

### tutorial.gui.controller.IGuiImpl.setSystemEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiImpl"
}

### tutorial.gui.controller.IGuiImpl.setTriggers

- Kind: method
- Signature: (self, componentID, triggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiImpl"
}

### tutorial.gui.controller.IGuiImpl.setViewCriteria

- Kind: method
- Signature: (self, componentID, viewUniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiImpl"
}

### tutorial.gui.controller.IGuiImpl.showEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiImpl"
}

### tutorial.gui.controller.IGuiImpl.supportedViewTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller.IGuiImpl"
}

### tutorial.gui.controller.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### tutorial.gui.controller.TUTORIAL_TRIGGER_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "CLICK_OUTSIDE_TYPE", 
    "CLICK_TYPE", 
    "DISABLED", 
    "ENABLED", 
    "ENABLED_CHANGE", 
    "ESCAPE", 
    "VISIBLE_CHANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.controller._ComponentViewBinding

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "actualUniqueName", 
    "alias", 
    "desiredUniqueName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.controller._EFFECT_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "DISPLAY", 
    "ENABLED", 
    "HINT", 
    "OVERLAY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.controller._Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "IMPORTANT_HINT_SHOWING", 
    "ON_ANIMATION_COMPLETE", 
    "ON_COMPONENT_FOUND", 
    "ON_COMPONENT_LOST", 
    "ON_TRIGGER_ACTIVATED", 
    "START_TRAINING", 
    "STOP_TRAINING", 
    "UPDATE_TUTORIAL_HINTS", 
    "getState"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### tutorial.gui.controller._Event.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.controller._Event"
}

### tutorial.gui.controller._R_VIEWS_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### tutorial.gui.controller._TRIGGER_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "CLICK_OUTSIDE_TYPE", 
    "CLICK_TYPE", 
    "DISABLED", 
    "ENABLED", 
    "ENABLED_CHANGE", 
    "ESCAPE", 
    "VISIBLE_CHANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.controller._getComponentDescr

- Kind: function
- Signature: (componentID, cfgItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.gui.controller._getViewFilter

- Kind: function
- Signature: (supportedTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.gui.controller._isRView

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.gui.controller._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### tutorial.gui.controller._parseRView

- Kind: function
- Signature: (view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.gui.controller.lfilter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

Attributes JSON:
{
  "callable": true
}

### tutorial.gui.controller.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.controller.reduce

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

reduce(function, sequence[, initial]) -> value

Apply a function of two arguments cumulatively to the items of a sequence,
from left to right, so as to reduce the sequence to a single value.
For example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates
((((1+2)+3)+4)+5).  If initial is present, it is placed before the items
of the sequence in the calculation, and serves as a default when the
sequence is empty.

Attributes JSON:
{
  "callable": true
}

### tutorial.gui.controller.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- tutorial.gui.controller.ComponentDescr — DECLARES_METHOD → tutorial.gui.controller.ComponentDescr._asdict (Runtime class dictionary)
- tutorial.gui.controller.ComponentDescr — DECLARES_METHOD → tutorial.gui.controller.ComponentDescr._make (Runtime class dictionary)
- tutorial.gui.controller.ComponentDescr — DECLARES_METHOD → tutorial.gui.controller.ComponentDescr._replace (Runtime class dictionary)
- tutorial.gui.controller.ComponentDescr — DECLARES_PROPERTY → tutorial.gui.controller.ComponentDescr.ID (Runtime property descriptor)
- tutorial.gui.controller.ComponentDescr — DECLARES_PROPERTY → tutorial.gui.controller.ComponentDescr.path (Runtime property descriptor)
- tutorial.gui.controller.ComponentDescr — DECLARES_PROPERTY → tutorial.gui.controller.ComponentDescr.viewId (Runtime property descriptor)
- tutorial.gui.controller.ComponentDescr — DECLARES_PROPERTY → tutorial.gui.controller.ComponentDescr.viewType (Runtime property descriptor)
- tutorial.gui.controller.ComponentDescr — INHERITS → __builtin__.tuple (Runtime class __bases__)
- tutorial.gui.controller.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController._GuiController__addImplsListeners (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController._GuiController__doHideEffect (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController._GuiController__doSetComponentProps (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController._GuiController__doShowEffect (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController._GuiController__getClientTrigger (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController._GuiController__getComponentViewID (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController._GuiController__onComponentDisposed (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController._GuiController__onComponentFound (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController._GuiController__onEffectCompleted (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController._GuiController__onGuiInited (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController._GuiController__onTriggerActivated (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController._GuiController__removeImplsListeners (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController._GuiController__setDescriptions (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController._GuiController__setEnabled (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController._GuiController__setTriggers (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController._GuiController__tryToSetupGui (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController._getGui (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController._validate (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController.clear (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController.clearTriggers (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController.closeInteractiveHint (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController.fini (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController.getFoundComponentsIDs (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController.getViewTutorialID (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController.init (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController.playComponentAnimation (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController.setComponentProps (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController.setCriteria (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController.setHintsWithClientTriggers (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController.setTriggers (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController.setViewCriteria (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController.setup (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController.setupViewContextHints (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController.showInteractiveHint (Runtime class dictionary)
- tutorial.gui.controller.GuiController — DECLARES_METHOD → tutorial.gui.controller.GuiController.stopComponentAnimation (Runtime class dictionary)
- tutorial.gui.controller.GuiController — INHERITS → skeletons.tutorial.IGuiController (Runtime class __bases__)
- tutorial.gui.controller.GuiType — INHERITS → enum.IntEnum (Runtime class __bases__)
- tutorial.gui.controller.IGuiController — DECLARES_METHOD → tutorial.gui.controller.IGuiController.clear (Runtime class dictionary)
- tutorial.gui.controller.IGuiController — DECLARES_METHOD → tutorial.gui.controller.IGuiController.clearTriggers (Runtime class dictionary)
- tutorial.gui.controller.IGuiController — DECLARES_METHOD → tutorial.gui.controller.IGuiController.closeInteractiveHint (Runtime class dictionary)
- tutorial.gui.controller.IGuiController — DECLARES_METHOD → tutorial.gui.controller.IGuiController.fini (Runtime class dictionary)
- tutorial.gui.controller.IGuiController — DECLARES_METHOD → tutorial.gui.controller.IGuiController.getFoundComponentsIDs (Runtime class dictionary)
- tutorial.gui.controller.IGuiController — DECLARES_METHOD → tutorial.gui.controller.IGuiController.getViewTutorialID (Runtime class dictionary)
- tutorial.gui.controller.IGuiController — DECLARES_METHOD → tutorial.gui.controller.IGuiController.init (Runtime class dictionary)
- tutorial.gui.controller.IGuiController — DECLARES_METHOD → tutorial.gui.controller.IGuiController.playComponentAnimation (Runtime class dictionary)
- tutorial.gui.controller.IGuiController — DECLARES_METHOD → tutorial.gui.controller.IGuiController.setComponentProps (Runtime class dictionary)
- tutorial.gui.controller.IGuiController — DECLARES_METHOD → tutorial.gui.controller.IGuiController.setCriteria (Runtime class dictionary)
- tutorial.gui.controller.IGuiController — DECLARES_METHOD → tutorial.gui.controller.IGuiController.setHintsWithClientTriggers (Runtime class dictionary)
- tutorial.gui.controller.IGuiController — DECLARES_METHOD → tutorial.gui.controller.IGuiController.setTriggers (Runtime class dictionary)
- tutorial.gui.controller.IGuiController — DECLARES_METHOD → tutorial.gui.controller.IGuiController.setViewCriteria (Runtime class dictionary)
- tutorial.gui.controller.IGuiController — DECLARES_METHOD → tutorial.gui.controller.IGuiController.setup (Runtime class dictionary)
- tutorial.gui.controller.IGuiController — DECLARES_METHOD → tutorial.gui.controller.IGuiController.setupViewContextHints (Runtime class dictionary)
- tutorial.gui.controller.IGuiController — DECLARES_METHOD → tutorial.gui.controller.IGuiController.showInteractiveHint (Runtime class dictionary)
- tutorial.gui.controller.IGuiController — DECLARES_METHOD → tutorial.gui.controller.IGuiController.stopComponentAnimation (Runtime class dictionary)
- tutorial.gui.controller.IGuiController — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.controller.IGuiImpl — DECLARES_METHOD → tutorial.gui.controller.IGuiImpl.clear (Runtime class dictionary)
- tutorial.gui.controller.IGuiImpl — DECLARES_METHOD → tutorial.gui.controller.IGuiImpl.fini (Runtime class dictionary)
- tutorial.gui.controller.IGuiImpl — DECLARES_METHOD → tutorial.gui.controller.IGuiImpl.hideEffect (Runtime class dictionary)
- tutorial.gui.controller.IGuiImpl — DECLARES_METHOD → tutorial.gui.controller.IGuiImpl.isInited (Runtime class dictionary)
- tutorial.gui.controller.IGuiImpl — DECLARES_METHOD → tutorial.gui.controller.IGuiImpl.setCriteria (Runtime class dictionary)
- tutorial.gui.controller.IGuiImpl — DECLARES_METHOD → tutorial.gui.controller.IGuiImpl.setDescriptions (Runtime class dictionary)
- tutorial.gui.controller.IGuiImpl — DECLARES_METHOD → tutorial.gui.controller.IGuiImpl.setSystemEnabled (Runtime class dictionary)
- tutorial.gui.controller.IGuiImpl — DECLARES_METHOD → tutorial.gui.controller.IGuiImpl.setTriggers (Runtime class dictionary)
- tutorial.gui.controller.IGuiImpl — DECLARES_METHOD → tutorial.gui.controller.IGuiImpl.setViewCriteria (Runtime class dictionary)
- tutorial.gui.controller.IGuiImpl — DECLARES_METHOD → tutorial.gui.controller.IGuiImpl.showEffect (Runtime class dictionary)
- tutorial.gui.controller.IGuiImpl — DECLARES_METHOD → tutorial.gui.controller.IGuiImpl.supportedViewTypes (Runtime class dictionary)
- tutorial.gui.controller.IGuiImpl — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.controller.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- tutorial.gui.controller.TUTORIAL_TRIGGER_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.controller._ComponentViewBinding — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.controller._EFFECT_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.controller._Event — DECLARES_METHOD → tutorial.gui.controller._Event.getState (Runtime class dictionary)
- tutorial.gui.controller._Event — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- tutorial.gui.controller._TRIGGER_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.controller.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- tutorial.gui.controller — IMPORTS → gui.shared.events (Runtime module namespace reference)
- tutorial.gui.controller — IMPORTS → logging (Runtime module namespace reference)
- tutorial.gui.controller — IMPORTS → tutorial.doc_loader.gui_config (Runtime module namespace reference)
- tutorial.gui.controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:01Z | runtime_introspection | Read-only REPL inventory: 94 symbols and 89 relationships.
