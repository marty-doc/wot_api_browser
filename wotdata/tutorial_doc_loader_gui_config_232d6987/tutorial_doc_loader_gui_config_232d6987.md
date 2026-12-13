# tutorial.doc_loader.gui_config runtime API

- Module: tutorial.doc_loader.gui_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:00Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### tutorial.doc_loader.gui_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "LOG_ERROR", 
    "TWEEN_EFFECT_TYPES", 
    "_CommandData", 
    "_ITEM_TYPE", 
    "_ItemConfig", 
    "_SceneConfig", 
    "_TutorialConfig", 
    "_cache", 
    "_getEnumValueByName", 
    "_listToBitmask", 
    "_readConfig", 
    "absolute_import", 
    "clearConfig", 
    "getitem", 
    "namedtuple", 
    "readConfig", 
    "resource_helper", 
    "viewitems", 
    "viewvalues"
  ]
}

### tutorial.doc_loader.gui_config.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.doc_loader.gui_config.TWEEN_EFFECT_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALPHA", 
    "BOTTOM", 
    "LEFT", 
    "RIGHT", 
    "TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.doc_loader.gui_config._CommandData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_CommandData(type, name, args)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "name", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### tutorial.doc_loader.gui_config._CommandData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._CommandData"
}

### tutorial.doc_loader.gui_config._CommandData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _CommandData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._CommandData"
}

### tutorial.doc_loader.gui_config._CommandData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _CommandData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._CommandData"
}

### tutorial.doc_loader.gui_config._CommandData.args

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.gui_config._CommandData"
}

### tutorial.doc_loader.gui_config._CommandData.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.gui_config._CommandData"
}

### tutorial.doc_loader.gui_config._CommandData.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.gui_config._CommandData"
}

### tutorial.doc_loader.gui_config._ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BOOL", 
    "CLASS", 
    "DICT", 
    "FLOAT", 
    "INTEGER", 
    "LIST", 
    "SEQ_PAIRS", 
    "STRING", 
    "URL", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.doc_loader.gui_config._ItemConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ItemConfig__anim", 
    "_ItemConfig__effectBuilders", 
    "_ItemConfig__padding", 
    "_ItemConfig__path", 
    "_ItemConfig__view", 
    "_defaultAnimConfig", 
    "_defaultPadding", 
    "anim", 
    "effectBuilders", 
    "padding", 
    "path", 
    "view"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.doc_loader.gui_config._ItemConfig._defaultAnimConfig

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._ItemConfig"
}

### tutorial.doc_loader.gui_config._ItemConfig._defaultPadding

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._ItemConfig"
}

### tutorial.doc_loader.gui_config._ItemConfig.anim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.gui_config._ItemConfig"
}

### tutorial.doc_loader.gui_config._ItemConfig.effectBuilders

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.gui_config._ItemConfig"
}

### tutorial.doc_loader.gui_config._ItemConfig.padding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.gui_config._ItemConfig"
}

### tutorial.doc_loader.gui_config._ItemConfig.path

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.gui_config._ItemConfig"
}

### tutorial.doc_loader.gui_config._ItemConfig.view

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.gui_config._ItemConfig"
}

### tutorial.doc_loader.gui_config._SceneConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_SceneConfig(sceneID, event)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "event", 
    "sceneID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### tutorial.doc_loader.gui_config._SceneConfig._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._SceneConfig"
}

### tutorial.doc_loader.gui_config._SceneConfig._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _SceneConfig object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._SceneConfig"
}

### tutorial.doc_loader.gui_config._SceneConfig._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _SceneConfig object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._SceneConfig"
}

### tutorial.doc_loader.gui_config._SceneConfig.event

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.gui_config._SceneConfig"
}

### tutorial.doc_loader.gui_config._SceneConfig.sceneID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.gui_config._SceneConfig"
}

### tutorial.doc_loader.gui_config._TutorialConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_TutorialConfig__commands", 
    "_TutorialConfig__guiItems", 
    "_TutorialConfig__scenes", 
    "getCommand", 
    "getCommands", 
    "getItem", 
    "getItems", 
    "getSceneEvent", 
    "getSceneID", 
    "isEmpty"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.doc_loader.gui_config._TutorialConfig.getCommand

- Kind: method
- Signature: (self, commandID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._TutorialConfig"
}

### tutorial.doc_loader.gui_config._TutorialConfig.getCommands

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._TutorialConfig"
}

### tutorial.doc_loader.gui_config._TutorialConfig.getItem

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._TutorialConfig"
}

### tutorial.doc_loader.gui_config._TutorialConfig.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._TutorialConfig"
}

### tutorial.doc_loader.gui_config._TutorialConfig.getSceneEvent

- Kind: method
- Signature: (self, sceneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._TutorialConfig"
}

### tutorial.doc_loader.gui_config._TutorialConfig.getSceneID

- Kind: method
- Signature: (self, guiPage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._TutorialConfig"
}

### tutorial.doc_loader.gui_config._TutorialConfig.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._TutorialConfig"
}

### tutorial.doc_loader.gui_config._getEnumValueByName

- Kind: function
- Signature: (name, enum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.doc_loader.gui_config._listToBitmask

- Kind: function
- Signature: (flagNamesList, flagsEnum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.doc_loader.gui_config._readConfig

- Kind: function
- Signature: (ctx, root, parentTag, childTag, itemClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.doc_loader.gui_config.clearConfig

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.doc_loader.gui_config.getitem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getitem(a, b) -- Same as a[b].

Attributes JSON:
{
  "callable": true
}

### tutorial.doc_loader.gui_config.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.doc_loader.gui_config.readConfig

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.doc_loader.gui_config.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.doc_loader.gui_config.viewvalues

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

- tutorial.doc_loader.gui_config.TWEEN_EFFECT_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.gui_config._CommandData — DECLARES_METHOD → tutorial.doc_loader.gui_config._CommandData._asdict (Runtime class dictionary)
- tutorial.doc_loader.gui_config._CommandData — DECLARES_METHOD → tutorial.doc_loader.gui_config._CommandData._make (Runtime class dictionary)
- tutorial.doc_loader.gui_config._CommandData — DECLARES_METHOD → tutorial.doc_loader.gui_config._CommandData._replace (Runtime class dictionary)
- tutorial.doc_loader.gui_config._CommandData — DECLARES_PROPERTY → tutorial.doc_loader.gui_config._CommandData.args (Runtime property descriptor)
- tutorial.doc_loader.gui_config._CommandData — DECLARES_PROPERTY → tutorial.doc_loader.gui_config._CommandData.name (Runtime property descriptor)
- tutorial.doc_loader.gui_config._CommandData — DECLARES_PROPERTY → tutorial.doc_loader.gui_config._CommandData.type (Runtime property descriptor)
- tutorial.doc_loader.gui_config._CommandData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- tutorial.doc_loader.gui_config._ITEM_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.gui_config._ItemConfig — DECLARES_METHOD → tutorial.doc_loader.gui_config._ItemConfig._defaultAnimConfig (Runtime class dictionary)
- tutorial.doc_loader.gui_config._ItemConfig — DECLARES_METHOD → tutorial.doc_loader.gui_config._ItemConfig._defaultPadding (Runtime class dictionary)
- tutorial.doc_loader.gui_config._ItemConfig — DECLARES_PROPERTY → tutorial.doc_loader.gui_config._ItemConfig.anim (Runtime property descriptor)
- tutorial.doc_loader.gui_config._ItemConfig — DECLARES_PROPERTY → tutorial.doc_loader.gui_config._ItemConfig.effectBuilders (Runtime property descriptor)
- tutorial.doc_loader.gui_config._ItemConfig — DECLARES_PROPERTY → tutorial.doc_loader.gui_config._ItemConfig.padding (Runtime property descriptor)
- tutorial.doc_loader.gui_config._ItemConfig — DECLARES_PROPERTY → tutorial.doc_loader.gui_config._ItemConfig.path (Runtime property descriptor)
- tutorial.doc_loader.gui_config._ItemConfig — DECLARES_PROPERTY → tutorial.doc_loader.gui_config._ItemConfig.view (Runtime property descriptor)
- tutorial.doc_loader.gui_config._ItemConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.gui_config._SceneConfig — DECLARES_METHOD → tutorial.doc_loader.gui_config._SceneConfig._asdict (Runtime class dictionary)
- tutorial.doc_loader.gui_config._SceneConfig — DECLARES_METHOD → tutorial.doc_loader.gui_config._SceneConfig._make (Runtime class dictionary)
- tutorial.doc_loader.gui_config._SceneConfig — DECLARES_METHOD → tutorial.doc_loader.gui_config._SceneConfig._replace (Runtime class dictionary)
- tutorial.doc_loader.gui_config._SceneConfig — DECLARES_PROPERTY → tutorial.doc_loader.gui_config._SceneConfig.event (Runtime property descriptor)
- tutorial.doc_loader.gui_config._SceneConfig — DECLARES_PROPERTY → tutorial.doc_loader.gui_config._SceneConfig.sceneID (Runtime property descriptor)
- tutorial.doc_loader.gui_config._SceneConfig — INHERITS → __builtin__.tuple (Runtime class __bases__)
- tutorial.doc_loader.gui_config._TutorialConfig — DECLARES_METHOD → tutorial.doc_loader.gui_config._TutorialConfig.getCommand (Runtime class dictionary)
- tutorial.doc_loader.gui_config._TutorialConfig — DECLARES_METHOD → tutorial.doc_loader.gui_config._TutorialConfig.getCommands (Runtime class dictionary)
- tutorial.doc_loader.gui_config._TutorialConfig — DECLARES_METHOD → tutorial.doc_loader.gui_config._TutorialConfig.getItem (Runtime class dictionary)
- tutorial.doc_loader.gui_config._TutorialConfig — DECLARES_METHOD → tutorial.doc_loader.gui_config._TutorialConfig.getItems (Runtime class dictionary)
- tutorial.doc_loader.gui_config._TutorialConfig — DECLARES_METHOD → tutorial.doc_loader.gui_config._TutorialConfig.getSceneEvent (Runtime class dictionary)
- tutorial.doc_loader.gui_config._TutorialConfig — DECLARES_METHOD → tutorial.doc_loader.gui_config._TutorialConfig.getSceneID (Runtime class dictionary)
- tutorial.doc_loader.gui_config._TutorialConfig — DECLARES_METHOD → tutorial.doc_loader.gui_config._TutorialConfig.isEmpty (Runtime class dictionary)
- tutorial.doc_loader.gui_config._TutorialConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.gui_config — IMPORTS → resource_helper (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:00Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 32 relationships.
