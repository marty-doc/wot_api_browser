# gui.Scaleform.framework.entities.View runtime API

- Module: gui.Scaleform.framework.entities.View
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:18Z
- Symbols: 83
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.entities.View

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "AbstractViewMeta", 
    "BigWorld", 
    "EntityState", 
    "FocusEvent", 
    "ITutorialLoader", 
    "SequenceIDGenerator", 
    "SoftException", 
    "UIFrameworkImpl", 
    "View", 
    "ViewInterface", 
    "ViewKey", 
    "ViewKeyDynamic", 
    "ViewSoundExtension", 
    "_ViewKey", 
    "_logger", 
    "_view_id_generator", 
    "absolute_import", 
    "dependency", 
    "hints_layout", 
    "logging", 
    "namedtuple", 
    "typing", 
    "uniprof"
  ]
}

### gui.Scaleform.framework.entities.View.AbstractViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onFocusIn"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.framework.entities.View.AbstractViewMeta.onFocusIn

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.AbstractViewMeta"
}

### gui.Scaleform.framework.entities.View.EntityState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CREATED", 
    "CREATING", 
    "DISPOSED", 
    "DISPOSING", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.entities.View.FocusEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COMPONENT_FOCUSED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.framework.entities.View.ITutorialLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "gui", 
    "hintsManager", 
    "init", 
    "isRunning", 
    "isTutorialStopped", 
    "refuse", 
    "run", 
    "stop", 
    "tutorial", 
    "tutorialID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.entities.View.ITutorialLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.ITutorialLoader"
}

### gui.Scaleform.framework.entities.View.ITutorialLoader.gui

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ITutorialLoader"
}

### gui.Scaleform.framework.entities.View.ITutorialLoader.hintsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ITutorialLoader"
}

### gui.Scaleform.framework.entities.View.ITutorialLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.ITutorialLoader"
}

### gui.Scaleform.framework.entities.View.ITutorialLoader.isRunning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ITutorialLoader"
}

### gui.Scaleform.framework.entities.View.ITutorialLoader.isTutorialStopped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.ITutorialLoader"
}

### gui.Scaleform.framework.entities.View.ITutorialLoader.refuse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.ITutorialLoader"
}

### gui.Scaleform.framework.entities.View.ITutorialLoader.run

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.ITutorialLoader"
}

### gui.Scaleform.framework.entities.View.ITutorialLoader.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.ITutorialLoader"
}

### gui.Scaleform.framework.entities.View.ITutorialLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ITutorialLoader"
}

### gui.Scaleform.framework.entities.View.ITutorialLoader.tutorialID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ITutorialLoader"
}

### gui.Scaleform.framework.entities.View.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.entities.View.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.SequenceIDGenerator"
}

### gui.Scaleform.framework.entities.View.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.SequenceIDGenerator"
}

### gui.Scaleform.framework.entities.View.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.SequenceIDGenerator"
}

### gui.Scaleform.framework.entities.View.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.SequenceIDGenerator"
}

### gui.Scaleform.framework.entities.View.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.SequenceIDGenerator"
}

### gui.Scaleform.framework.entities.View.SoftException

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

### gui.Scaleform.framework.entities.View.UIFrameworkImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### gui.Scaleform.framework.entities.View.View

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_View__tutorialLoader", 
    "_destroy", 
    "_populate", 
    "alias", 
    "canBeClosed", 
    "getCurrentScope", 
    "getParentWindow", 
    "getSubContainersSettings", 
    "getUniqueName", 
    "initSoundManager", 
    "isViewModal", 
    "isVisible", 
    "key", 
    "layer", 
    "onFocusIn", 
    "setCurrentScope", 
    "setParentWindow", 
    "setSettings", 
    "setUniqueName", 
    "settings", 
    "setupContextHints", 
    "soundManager", 
    "uiImpl", 
    "uniqueName", 
    "viewScope"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta", 
    "gui.Scaleform.framework.entities.view_interface.ViewInterface"
  ]
}

### gui.Scaleform.framework.entities.View.View._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.getCurrentScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.getSubContainersSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.getUniqueName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.initSoundManager

- Kind: method
- Signature: (self, soundSpace)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.isViewModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.onFocusIn

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.setCurrentScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.setParentWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.setUniqueName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.setupContextHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.viewScope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.ViewInterface

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "alias", 
    "getAlias", 
    "getCurrentScope", 
    "getSubContainersSettings", 
    "getUniqueName", 
    "isViewModal", 
    "key", 
    "layer", 
    "setAlias", 
    "setCurrentScope", 
    "setUniqueName", 
    "settings", 
    "soundManager", 
    "uiImpl", 
    "uniqueName", 
    "viewScope"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.entities.View.ViewInterface.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.getCurrentScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.getSubContainersSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.getUniqueName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.isViewModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.setAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.setCurrentScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.setUniqueName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.viewScope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.Scaleform.framework.entities.View.ViewKeyDynamic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View.ViewKey"
  ]
}

### gui.Scaleform.framework.entities.View.ViewSoundExtension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ViewSoundExtension__commonSoundManagers", 
    "destroySoundManager", 
    "initSoundManager", 
    "soundManager", 
    "startSoundSpace"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.entities.View.ViewSoundExtension.destroySoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.ViewSoundExtension"
}

### gui.Scaleform.framework.entities.View.ViewSoundExtension.initSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.ViewSoundExtension"
}

### gui.Scaleform.framework.entities.View.ViewSoundExtension.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ViewSoundExtension"
}

### gui.Scaleform.framework.entities.View.ViewSoundExtension.startSoundSpace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View.ViewSoundExtension"
}

### gui.Scaleform.framework.entities.View._ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ViewKey(alias, name)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alias", 
    "name"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.framework.entities.View._ViewKey._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View._ViewKey"
}

### gui.Scaleform.framework.entities.View._ViewKey._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ViewKey object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View._ViewKey"
}

### gui.Scaleform.framework.entities.View._ViewKey._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ViewKey object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.View._ViewKey"
}

### gui.Scaleform.framework.entities.View._ViewKey.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View._ViewKey"
}

### gui.Scaleform.framework.entities.View._ViewKey.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View._ViewKey"
}

### gui.Scaleform.framework.entities.View._logger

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

### gui.Scaleform.framework.entities.View._view_id_generator

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_SequenceIDGenerator__lowBound", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__sequenceID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__highBound", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "ids_generators.SequenceIDGenerator"
}

### gui.Scaleform.framework.entities.View.namedtuple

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

- gui.Scaleform.framework.entities.View.AbstractViewMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.View.AbstractViewMeta.onFocusIn (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.AbstractViewMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.EntityState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.FocusEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.ITutorialLoader — DECLARES_METHOD → gui.Scaleform.framework.entities.View.ITutorialLoader.fini (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ITutorialLoader — DECLARES_METHOD → gui.Scaleform.framework.entities.View.ITutorialLoader.init (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ITutorialLoader — DECLARES_METHOD → gui.Scaleform.framework.entities.View.ITutorialLoader.isTutorialStopped (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ITutorialLoader — DECLARES_METHOD → gui.Scaleform.framework.entities.View.ITutorialLoader.refuse (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ITutorialLoader — DECLARES_METHOD → gui.Scaleform.framework.entities.View.ITutorialLoader.run (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ITutorialLoader — DECLARES_METHOD → gui.Scaleform.framework.entities.View.ITutorialLoader.stop (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ITutorialLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.ITutorialLoader.gui (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ITutorialLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.ITutorialLoader.hintsManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ITutorialLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.ITutorialLoader.isRunning (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ITutorialLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.ITutorialLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ITutorialLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.ITutorialLoader.tutorialID (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ITutorialLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.framework.entities.View.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.framework.entities.View.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.framework.entities.View.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.SequenceIDGenerator — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.SequenceIDGenerator — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.UIFrameworkImpl — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.ViewInterface — DECLARES_METHOD → gui.Scaleform.framework.entities.View.ViewInterface.getAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ViewInterface — DECLARES_METHOD → gui.Scaleform.framework.entities.View.ViewInterface.getCurrentScope (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ViewInterface — DECLARES_METHOD → gui.Scaleform.framework.entities.View.ViewInterface.getSubContainersSettings (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ViewInterface — DECLARES_METHOD → gui.Scaleform.framework.entities.View.ViewInterface.getUniqueName (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ViewInterface — DECLARES_METHOD → gui.Scaleform.framework.entities.View.ViewInterface.isViewModal (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ViewInterface — DECLARES_METHOD → gui.Scaleform.framework.entities.View.ViewInterface.setAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ViewInterface — DECLARES_METHOD → gui.Scaleform.framework.entities.View.ViewInterface.setCurrentScope (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ViewInterface — DECLARES_METHOD → gui.Scaleform.framework.entities.View.ViewInterface.setUniqueName (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ViewInterface — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.ViewInterface.alias (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ViewInterface — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.ViewInterface.key (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ViewInterface — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.ViewInterface.layer (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ViewInterface — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.ViewInterface.settings (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ViewInterface — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.ViewInterface.soundManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ViewInterface — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.ViewInterface.uiImpl (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ViewInterface — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.ViewInterface.uniqueName (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ViewInterface — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.ViewInterface.viewScope (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ViewInterface — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.ViewKeyDynamic — INHERITS → gui.Scaleform.framework.entities.View.ViewKey (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.ViewSoundExtension — DECLARES_METHOD → gui.Scaleform.framework.entities.View.ViewSoundExtension.destroySoundManager (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ViewSoundExtension — DECLARES_METHOD → gui.Scaleform.framework.entities.View.ViewSoundExtension.initSoundManager (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ViewSoundExtension — DECLARES_METHOD → gui.Scaleform.framework.entities.View.ViewSoundExtension.startSoundSpace (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ViewSoundExtension — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.ViewSoundExtension.soundManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ViewSoundExtension — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.View — DECLARES_METHOD → gui.Scaleform.framework.entities.View.View._destroy (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View — DECLARES_METHOD → gui.Scaleform.framework.entities.View.View._populate (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View — DECLARES_METHOD → gui.Scaleform.framework.entities.View.View.canBeClosed (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View — DECLARES_METHOD → gui.Scaleform.framework.entities.View.View.getCurrentScope (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View — DECLARES_METHOD → gui.Scaleform.framework.entities.View.View.getParentWindow (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View — DECLARES_METHOD → gui.Scaleform.framework.entities.View.View.getSubContainersSettings (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View — DECLARES_METHOD → gui.Scaleform.framework.entities.View.View.getUniqueName (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View — DECLARES_METHOD → gui.Scaleform.framework.entities.View.View.initSoundManager (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View — DECLARES_METHOD → gui.Scaleform.framework.entities.View.View.isViewModal (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View — DECLARES_METHOD → gui.Scaleform.framework.entities.View.View.isVisible (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View — DECLARES_METHOD → gui.Scaleform.framework.entities.View.View.onFocusIn (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View — DECLARES_METHOD → gui.Scaleform.framework.entities.View.View.setCurrentScope (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View — DECLARES_METHOD → gui.Scaleform.framework.entities.View.View.setParentWindow (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View — DECLARES_METHOD → gui.Scaleform.framework.entities.View.View.setSettings (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View — DECLARES_METHOD → gui.Scaleform.framework.entities.View.View.setUniqueName (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View — DECLARES_METHOD → gui.Scaleform.framework.entities.View.View.setupContextHints (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.View.alias (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.View — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.View.key (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.View — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.View.layer (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.View — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.View.settings (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.View — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.View.soundManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.View — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.View.uiImpl (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.View — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.View.uniqueName (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.View — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View.View.viewScope (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.View — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.View — INHERITS → gui.Scaleform.framework.entities.view_interface.ViewInterface (Runtime class __bases__)
- gui.Scaleform.framework.entities.View._ViewKey — DECLARES_METHOD → gui.Scaleform.framework.entities.View._ViewKey._asdict (Runtime class dictionary)
- gui.Scaleform.framework.entities.View._ViewKey — DECLARES_METHOD → gui.Scaleform.framework.entities.View._ViewKey._make (Runtime class dictionary)
- gui.Scaleform.framework.entities.View._ViewKey — DECLARES_METHOD → gui.Scaleform.framework.entities.View._ViewKey._replace (Runtime class dictionary)
- gui.Scaleform.framework.entities.View._ViewKey — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View._ViewKey.alias (Runtime property descriptor)
- gui.Scaleform.framework.entities.View._ViewKey — DECLARES_PROPERTY → gui.Scaleform.framework.entities.View._ViewKey.name (Runtime property descriptor)
- gui.Scaleform.framework.entities.View._ViewKey — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.framework.entities.View — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.framework.entities.View — EXPOSES_RUNTIME_INSTANCE → ids_generators.SequenceIDGenerator (Instance found in module global namespace)
- gui.Scaleform.framework.entities.View — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.framework.entities.View — IMPORTS → gui.doc_loaders.hints_layout (Runtime module namespace reference)
- gui.Scaleform.framework.entities.View — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.framework.entities.View — IMPORTS → helpers.uniprof (Runtime module namespace reference)
- gui.Scaleform.framework.entities.View — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.framework.entities.View — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:18Z | runtime_introspection | Read-only REPL inventory: 83 symbols and 88 relationships.
