# tutorial.gui.impl.gui_impl runtime API

- Module: tutorial.gui.impl.gui_impl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:02Z
- Symbols: 108
- Resources: 0

## Runtime symbols

### tutorial.gui.impl.gui_impl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "ComponentDescriptionModel", 
    "CriterionModel", 
    "Event", 
    "EventManager", 
    "GuiType", 
    "IGuiImpl", 
    "IGuiLoader", 
    "SoftException", 
    "TUTORIAL_EFFECT_TYPES", 
    "TUTORIAL_TRIGGER_TYPES", 
    "TriggersModel", 
    "TutorialModel", 
    "ViewCriterionModel", 
    "ViewDescriptionModel", 
    "WulfGuiImpl", 
    "_logger", 
    "absolute_import", 
    "args2params", 
    "defaultdict", 
    "dependency", 
    "effects_impl", 
    "findIndexes", 
    "findItems", 
    "logging", 
    "typing"
  ]
}

### tutorial.gui.impl.gui_impl.ComponentDescriptionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getComponentId", 
    "getPath", 
    "getViewId", 
    "setComponentId", 
    "setPath", 
    "setViewId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### tutorial.gui.impl.gui_impl.ComponentDescriptionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.ComponentDescriptionModel"
}

### tutorial.gui.impl.gui_impl.ComponentDescriptionModel.getComponentId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.ComponentDescriptionModel"
}

### tutorial.gui.impl.gui_impl.ComponentDescriptionModel.getPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.ComponentDescriptionModel"
}

### tutorial.gui.impl.gui_impl.ComponentDescriptionModel.getViewId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.ComponentDescriptionModel"
}

### tutorial.gui.impl.gui_impl.ComponentDescriptionModel.setComponentId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.ComponentDescriptionModel"
}

### tutorial.gui.impl.gui_impl.ComponentDescriptionModel.setPath

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.ComponentDescriptionModel"
}

### tutorial.gui.impl.gui_impl.ComponentDescriptionModel.setViewId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.ComponentDescriptionModel"
}

### tutorial.gui.impl.gui_impl.CriterionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getComponentId", 
    "getName", 
    "getValue", 
    "setComponentId", 
    "setName", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### tutorial.gui.impl.gui_impl.CriterionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.CriterionModel"
}

### tutorial.gui.impl.gui_impl.CriterionModel.getComponentId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.CriterionModel"
}

### tutorial.gui.impl.gui_impl.CriterionModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.CriterionModel"
}

### tutorial.gui.impl.gui_impl.CriterionModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.CriterionModel"
}

### tutorial.gui.impl.gui_impl.CriterionModel.setComponentId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.CriterionModel"
}

### tutorial.gui.impl.gui_impl.CriterionModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.CriterionModel"
}

### tutorial.gui.impl.gui_impl.CriterionModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.CriterionModel"
}

### tutorial.gui.impl.gui_impl.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### tutorial.gui.impl.gui_impl.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.Event"
}

### tutorial.gui.impl.gui_impl.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.impl.gui_impl.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.EventManager"
}

### tutorial.gui.impl.gui_impl.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.impl.gui_impl.EventManager"
}

### tutorial.gui.impl.gui_impl.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.EventManager"
}

### tutorial.gui.impl.gui_impl.GuiType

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

### tutorial.gui.impl.gui_impl.IGuiImpl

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

### tutorial.gui.impl.gui_impl.IGuiImpl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.IGuiImpl"
}

### tutorial.gui.impl.gui_impl.IGuiImpl.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.IGuiImpl"
}

### tutorial.gui.impl.gui_impl.IGuiImpl.hideEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.IGuiImpl"
}

### tutorial.gui.impl.gui_impl.IGuiImpl.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.IGuiImpl"
}

### tutorial.gui.impl.gui_impl.IGuiImpl.setCriteria

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.IGuiImpl"
}

### tutorial.gui.impl.gui_impl.IGuiImpl.setDescriptions

- Kind: method
- Signature: (self, descriptions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.IGuiImpl"
}

### tutorial.gui.impl.gui_impl.IGuiImpl.setSystemEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.IGuiImpl"
}

### tutorial.gui.impl.gui_impl.IGuiImpl.setTriggers

- Kind: method
- Signature: (self, componentID, triggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.IGuiImpl"
}

### tutorial.gui.impl.gui_impl.IGuiImpl.setViewCriteria

- Kind: method
- Signature: (self, componentID, viewUniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.IGuiImpl"
}

### tutorial.gui.impl.gui_impl.IGuiImpl.showEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.IGuiImpl"
}

### tutorial.gui.impl.gui_impl.IGuiImpl.supportedViewTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.IGuiImpl"
}

### tutorial.gui.impl.gui_impl.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.impl.gui_impl.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.impl.gui_impl.IGuiLoader"
}

### tutorial.gui.impl.gui_impl.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.IGuiLoader"
}

### tutorial.gui.impl.gui_impl.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.impl.gui_impl.IGuiLoader"
}

### tutorial.gui.impl.gui_impl.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.IGuiLoader"
}

### tutorial.gui.impl.gui_impl.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.impl.gui_impl.IGuiLoader"
}

### tutorial.gui.impl.gui_impl.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.impl.gui_impl.IGuiLoader"
}

### tutorial.gui.impl.gui_impl.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.impl.gui_impl.IGuiLoader"
}

### tutorial.gui.impl.gui_impl.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.impl.gui_impl.IGuiLoader"
}

### tutorial.gui.impl.gui_impl.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.impl.gui_impl.IGuiLoader"
}

### tutorial.gui.impl.gui_impl.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.impl.gui_impl.IGuiLoader"
}

### tutorial.gui.impl.gui_impl.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.impl.gui_impl.IGuiLoader"
}

### tutorial.gui.impl.gui_impl.SoftException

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

### tutorial.gui.impl.gui_impl.TUTORIAL_EFFECT_TYPES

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

### tutorial.gui.impl.gui_impl.TUTORIAL_TRIGGER_TYPES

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

### tutorial.gui.impl.gui_impl.TriggersModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getComponentId", 
    "getTriggers", 
    "getTriggersType", 
    "setComponentId", 
    "setTriggers"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### tutorial.gui.impl.gui_impl.TriggersModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.TriggersModel"
}

### tutorial.gui.impl.gui_impl.TriggersModel.getComponentId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.TriggersModel"
}

### tutorial.gui.impl.gui_impl.TriggersModel.getTriggers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.TriggersModel"
}

### tutorial.gui.impl.gui_impl.TriggersModel.getTriggersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.TriggersModel"
}

### tutorial.gui.impl.gui_impl.TriggersModel.setComponentId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.TriggersModel"
}

### tutorial.gui.impl.gui_impl.TriggersModel.setTriggers

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.TriggersModel"
}

### tutorial.gui.impl.gui_impl.TutorialModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_initialize", 
    "criteria", 
    "descriptions", 
    "effects", 
    "foundComponents", 
    "getCriteriaType", 
    "getDescriptionsType", 
    "getEffectsType", 
    "getEnabled", 
    "getFoundComponentsType", 
    "getTriggersType", 
    "getViewCriteriaType", 
    "onComponentDisposed", 
    "onComponentFound", 
    "onComponentUpdate", 
    "onEffectCompleted", 
    "onTriggerActivated", 
    "setEnabled", 
    "triggers", 
    "viewCriteria"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### tutorial.gui.impl.gui_impl.TutorialModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.TutorialModel"
}

### tutorial.gui.impl.gui_impl.TutorialModel.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.impl.gui_impl.TutorialModel"
}

### tutorial.gui.impl.gui_impl.TutorialModel.descriptions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.impl.gui_impl.TutorialModel"
}

### tutorial.gui.impl.gui_impl.TutorialModel.effects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.impl.gui_impl.TutorialModel"
}

### tutorial.gui.impl.gui_impl.TutorialModel.foundComponents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.impl.gui_impl.TutorialModel"
}

### tutorial.gui.impl.gui_impl.TutorialModel.getCriteriaType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.TutorialModel"
}

### tutorial.gui.impl.gui_impl.TutorialModel.getDescriptionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.TutorialModel"
}

### tutorial.gui.impl.gui_impl.TutorialModel.getEffectsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.TutorialModel"
}

### tutorial.gui.impl.gui_impl.TutorialModel.getEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.TutorialModel"
}

### tutorial.gui.impl.gui_impl.TutorialModel.getFoundComponentsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.TutorialModel"
}

### tutorial.gui.impl.gui_impl.TutorialModel.getTriggersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.TutorialModel"
}

### tutorial.gui.impl.gui_impl.TutorialModel.getViewCriteriaType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.TutorialModel"
}

### tutorial.gui.impl.gui_impl.TutorialModel.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.TutorialModel"
}

### tutorial.gui.impl.gui_impl.TutorialModel.triggers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.impl.gui_impl.TutorialModel"
}

### tutorial.gui.impl.gui_impl.TutorialModel.viewCriteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.impl.gui_impl.TutorialModel"
}

### tutorial.gui.impl.gui_impl.ViewCriterionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getComponentId", 
    "getViewUniqueId", 
    "setComponentId", 
    "setViewUniqueId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### tutorial.gui.impl.gui_impl.ViewCriterionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.ViewCriterionModel"
}

### tutorial.gui.impl.gui_impl.ViewCriterionModel.getComponentId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.ViewCriterionModel"
}

### tutorial.gui.impl.gui_impl.ViewCriterionModel.getViewUniqueId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.ViewCriterionModel"
}

### tutorial.gui.impl.gui_impl.ViewCriterionModel.setComponentId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.ViewCriterionModel"
}

### tutorial.gui.impl.gui_impl.ViewCriterionModel.setViewUniqueId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.ViewCriterionModel"
}

### tutorial.gui.impl.gui_impl.ViewDescriptionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getComponents", 
    "getComponentsType", 
    "getViewId", 
    "setComponents", 
    "setViewId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### tutorial.gui.impl.gui_impl.ViewDescriptionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.ViewDescriptionModel"
}

### tutorial.gui.impl.gui_impl.ViewDescriptionModel.getComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.ViewDescriptionModel"
}

### tutorial.gui.impl.gui_impl.ViewDescriptionModel.getComponentsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.ViewDescriptionModel"
}

### tutorial.gui.impl.gui_impl.ViewDescriptionModel.getViewId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.ViewDescriptionModel"
}

### tutorial.gui.impl.gui_impl.ViewDescriptionModel.setComponents

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.ViewDescriptionModel"
}

### tutorial.gui.impl.gui_impl.ViewDescriptionModel.setViewId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.ViewDescriptionModel"
}

### tutorial.gui.impl.gui_impl.WulfGuiImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_FORCE_PROXIED_TRIGGERS", 
    "_PROXIED_TRIGGERS", 
    "_SUPPORTED_EFFECTS", 
    "_SUPPORTED_TRIGGERS", 
    "_WulfGuiImpl__onComponentDisposed", 
    "_WulfGuiImpl__onComponentFound", 
    "_WulfGuiImpl__onEffectCompleted", 
    "_WulfGuiImpl__onTriggerActivated", 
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
    "tutorial.gui.IGuiImpl"
  ]
}

### tutorial.gui.impl.gui_impl.WulfGuiImpl._WulfGuiImpl__onComponentDisposed

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.WulfGuiImpl"
}

### tutorial.gui.impl.gui_impl.WulfGuiImpl._WulfGuiImpl__onComponentFound

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.WulfGuiImpl"
}

### tutorial.gui.impl.gui_impl.WulfGuiImpl._WulfGuiImpl__onEffectCompleted

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.WulfGuiImpl"
}

### tutorial.gui.impl.gui_impl.WulfGuiImpl._WulfGuiImpl__onTriggerActivated

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.WulfGuiImpl"
}

### tutorial.gui.impl.gui_impl.WulfGuiImpl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.WulfGuiImpl"
}

### tutorial.gui.impl.gui_impl.WulfGuiImpl.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.WulfGuiImpl"
}

### tutorial.gui.impl.gui_impl.WulfGuiImpl.hideEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.WulfGuiImpl"
}

### tutorial.gui.impl.gui_impl.WulfGuiImpl.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.WulfGuiImpl"
}

### tutorial.gui.impl.gui_impl.WulfGuiImpl.setCriteria

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.WulfGuiImpl"
}

### tutorial.gui.impl.gui_impl.WulfGuiImpl.setDescriptions

- Kind: method
- Signature: (self, descriptions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.WulfGuiImpl"
}

### tutorial.gui.impl.gui_impl.WulfGuiImpl.setSystemEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.WulfGuiImpl"
}

### tutorial.gui.impl.gui_impl.WulfGuiImpl.setTriggers

- Kind: method
- Signature: (self, componentID, triggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.WulfGuiImpl"
}

### tutorial.gui.impl.gui_impl.WulfGuiImpl.setViewCriteria

- Kind: method
- Signature: (self, componentID, viewUniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.WulfGuiImpl"
}

### tutorial.gui.impl.gui_impl.WulfGuiImpl.showEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.WulfGuiImpl"
}

### tutorial.gui.impl.gui_impl.WulfGuiImpl.supportedViewTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.gui_impl.WulfGuiImpl"
}

### tutorial.gui.impl.gui_impl._logger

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

### tutorial.gui.impl.gui_impl.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.gui.impl.gui_impl.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### tutorial.gui.impl.gui_impl.findIndexes

- Kind: function
- Signature: (arr, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.gui.impl.gui_impl.findItems

- Kind: function
- Signature: (arr, predicate)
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

- tutorial.gui.impl.gui_impl.ComponentDescriptionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.ComponentDescriptionModel._initialize (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.ComponentDescriptionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.ComponentDescriptionModel.getComponentId (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.ComponentDescriptionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.ComponentDescriptionModel.getPath (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.ComponentDescriptionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.ComponentDescriptionModel.getViewId (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.ComponentDescriptionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.ComponentDescriptionModel.setComponentId (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.ComponentDescriptionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.ComponentDescriptionModel.setPath (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.ComponentDescriptionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.ComponentDescriptionModel.setViewId (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.ComponentDescriptionModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- tutorial.gui.impl.gui_impl.CriterionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.CriterionModel._initialize (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.CriterionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.CriterionModel.getComponentId (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.CriterionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.CriterionModel.getName (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.CriterionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.CriterionModel.getValue (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.CriterionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.CriterionModel.setComponentId (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.CriterionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.CriterionModel.setName (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.CriterionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.CriterionModel.setValue (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.CriterionModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- tutorial.gui.impl.gui_impl.EventManager — DECLARES_METHOD → tutorial.gui.impl.gui_impl.EventManager.clear (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.EventManager — DECLARES_METHOD → tutorial.gui.impl.gui_impl.EventManager.register (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.EventManager — DECLARES_PROPERTY → tutorial.gui.impl.gui_impl.EventManager.hasAnyListener (Runtime property descriptor)
- tutorial.gui.impl.gui_impl.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.impl.gui_impl.Event — DECLARES_METHOD → tutorial.gui.impl.gui_impl.Event.clear (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- tutorial.gui.impl.gui_impl.GuiType — INHERITS → enum.IntEnum (Runtime class __bases__)
- tutorial.gui.impl.gui_impl.IGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.IGuiImpl.clear (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.IGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.IGuiImpl.fini (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.IGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.IGuiImpl.hideEffect (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.IGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.IGuiImpl.isInited (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.IGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.IGuiImpl.setCriteria (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.IGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.IGuiImpl.setDescriptions (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.IGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.IGuiImpl.setSystemEnabled (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.IGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.IGuiImpl.setTriggers (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.IGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.IGuiImpl.setViewCriteria (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.IGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.IGuiImpl.showEffect (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.IGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.IGuiImpl.supportedViewTypes (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.IGuiImpl — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.impl.gui_impl.IGuiLoader — DECLARES_METHOD → tutorial.gui.impl.gui_impl.IGuiLoader.fini (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.IGuiLoader — DECLARES_METHOD → tutorial.gui.impl.gui_impl.IGuiLoader.init (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.IGuiLoader — DECLARES_PROPERTY → tutorial.gui.impl.gui_impl.IGuiLoader.entitiesFactory (Runtime property descriptor)
- tutorial.gui.impl.gui_impl.IGuiLoader — DECLARES_PROPERTY → tutorial.gui.impl.gui_impl.IGuiLoader.formatters (Runtime property descriptor)
- tutorial.gui.impl.gui_impl.IGuiLoader — DECLARES_PROPERTY → tutorial.gui.impl.gui_impl.IGuiLoader.layoutManager (Runtime property descriptor)
- tutorial.gui.impl.gui_impl.IGuiLoader — DECLARES_PROPERTY → tutorial.gui.impl.gui_impl.IGuiLoader.resourceManager (Runtime property descriptor)
- tutorial.gui.impl.gui_impl.IGuiLoader — DECLARES_PROPERTY → tutorial.gui.impl.gui_impl.IGuiLoader.scale (Runtime property descriptor)
- tutorial.gui.impl.gui_impl.IGuiLoader — DECLARES_PROPERTY → tutorial.gui.impl.gui_impl.IGuiLoader.systemLocale (Runtime property descriptor)
- tutorial.gui.impl.gui_impl.IGuiLoader — DECLARES_PROPERTY → tutorial.gui.impl.gui_impl.IGuiLoader.tutorial (Runtime property descriptor)
- tutorial.gui.impl.gui_impl.IGuiLoader — DECLARES_PROPERTY → tutorial.gui.impl.gui_impl.IGuiLoader.uiLogger (Runtime property descriptor)
- tutorial.gui.impl.gui_impl.IGuiLoader — DECLARES_PROPERTY → tutorial.gui.impl.gui_impl.IGuiLoader.windowsManager (Runtime property descriptor)
- tutorial.gui.impl.gui_impl.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.impl.gui_impl.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- tutorial.gui.impl.gui_impl.TUTORIAL_EFFECT_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.impl.gui_impl.TUTORIAL_TRIGGER_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.impl.gui_impl.TriggersModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.TriggersModel._initialize (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.TriggersModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.TriggersModel.getComponentId (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.TriggersModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.TriggersModel.getTriggers (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.TriggersModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.TriggersModel.getTriggersType (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.TriggersModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.TriggersModel.setComponentId (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.TriggersModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.TriggersModel.setTriggers (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.TriggersModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- tutorial.gui.impl.gui_impl.TutorialModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.TutorialModel._initialize (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.TutorialModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.TutorialModel.getCriteriaType (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.TutorialModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.TutorialModel.getDescriptionsType (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.TutorialModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.TutorialModel.getEffectsType (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.TutorialModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.TutorialModel.getEnabled (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.TutorialModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.TutorialModel.getFoundComponentsType (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.TutorialModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.TutorialModel.getTriggersType (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.TutorialModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.TutorialModel.getViewCriteriaType (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.TutorialModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.TutorialModel.setEnabled (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.TutorialModel — DECLARES_PROPERTY → tutorial.gui.impl.gui_impl.TutorialModel.criteria (Runtime property descriptor)
- tutorial.gui.impl.gui_impl.TutorialModel — DECLARES_PROPERTY → tutorial.gui.impl.gui_impl.TutorialModel.descriptions (Runtime property descriptor)
- tutorial.gui.impl.gui_impl.TutorialModel — DECLARES_PROPERTY → tutorial.gui.impl.gui_impl.TutorialModel.effects (Runtime property descriptor)
- tutorial.gui.impl.gui_impl.TutorialModel — DECLARES_PROPERTY → tutorial.gui.impl.gui_impl.TutorialModel.foundComponents (Runtime property descriptor)
- tutorial.gui.impl.gui_impl.TutorialModel — DECLARES_PROPERTY → tutorial.gui.impl.gui_impl.TutorialModel.triggers (Runtime property descriptor)
- tutorial.gui.impl.gui_impl.TutorialModel — DECLARES_PROPERTY → tutorial.gui.impl.gui_impl.TutorialModel.viewCriteria (Runtime property descriptor)
- tutorial.gui.impl.gui_impl.TutorialModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- tutorial.gui.impl.gui_impl.ViewCriterionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.ViewCriterionModel._initialize (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.ViewCriterionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.ViewCriterionModel.getComponentId (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.ViewCriterionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.ViewCriterionModel.getViewUniqueId (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.ViewCriterionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.ViewCriterionModel.setComponentId (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.ViewCriterionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.ViewCriterionModel.setViewUniqueId (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.ViewCriterionModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- tutorial.gui.impl.gui_impl.ViewDescriptionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.ViewDescriptionModel._initialize (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.ViewDescriptionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.ViewDescriptionModel.getComponents (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.ViewDescriptionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.ViewDescriptionModel.getComponentsType (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.ViewDescriptionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.ViewDescriptionModel.getViewId (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.ViewDescriptionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.ViewDescriptionModel.setComponents (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.ViewDescriptionModel — DECLARES_METHOD → tutorial.gui.impl.gui_impl.ViewDescriptionModel.setViewId (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.ViewDescriptionModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- tutorial.gui.impl.gui_impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.WulfGuiImpl._WulfGuiImpl__onComponentDisposed (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.WulfGuiImpl._WulfGuiImpl__onComponentFound (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.WulfGuiImpl._WulfGuiImpl__onEffectCompleted (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.WulfGuiImpl._WulfGuiImpl__onTriggerActivated (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.WulfGuiImpl.clear (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.WulfGuiImpl.fini (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.WulfGuiImpl.hideEffect (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.WulfGuiImpl.isInited (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.WulfGuiImpl.setCriteria (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.WulfGuiImpl.setDescriptions (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.WulfGuiImpl.setSystemEnabled (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.WulfGuiImpl.setTriggers (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.WulfGuiImpl.setViewCriteria (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.WulfGuiImpl.showEffect (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.gui_impl.WulfGuiImpl.supportedViewTypes (Runtime class dictionary)
- tutorial.gui.impl.gui_impl.WulfGuiImpl — INHERITS → tutorial.gui.IGuiImpl (Runtime class __bases__)
- tutorial.gui.impl.gui_impl.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- tutorial.gui.impl.gui_impl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- tutorial.gui.impl.gui_impl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- tutorial.gui.impl.gui_impl — IMPORTS → logging (Runtime module namespace reference)
- tutorial.gui.impl.gui_impl — IMPORTS → tutorial.gui.impl.effects (Runtime module namespace reference)
- tutorial.gui.impl.gui_impl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:02Z | runtime_introspection | Read-only REPL inventory: 108 symbols and 108 relationships.
