# tutorial.doc_loader.gui_config runtime API

- Module: tutorial.doc_loader.gui_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:46Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### tutorial.doc_loader.gui_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### tutorial.doc_loader.gui_config.TWEEN_EFFECT_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "attribute_count": 7, 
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
  "owner_class": "tutorial.doc_loader.gui_config._CommandData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.gui_config._CommandData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _CommandData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._CommandData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.gui_config._CommandData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _CommandData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._CommandData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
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
  "attribute_count": 12, 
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
  "attribute_count": 12, 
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
  "owner_class": "tutorial.doc_loader.gui_config._ItemConfig", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/gui_config.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.gui_config._ItemConfig._defaultPadding

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._ItemConfig", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/gui_config.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 6, 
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
  "owner_class": "tutorial.doc_loader.gui_config._SceneConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.gui_config._SceneConfig._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _SceneConfig object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._SceneConfig", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.gui_config._SceneConfig._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _SceneConfig object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._SceneConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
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
  "attribute_count": 10, 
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
  "owner_class": "tutorial.doc_loader.gui_config._TutorialConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "commandID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/gui_config.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.gui_config._TutorialConfig.getCommands

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._TutorialConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/gui_config.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.gui_config._TutorialConfig.getItem

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._TutorialConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/gui_config.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.gui_config._TutorialConfig.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._TutorialConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/gui_config.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.gui_config._TutorialConfig.getSceneEvent

- Kind: method
- Signature: (self, sceneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._TutorialConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/gui_config.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.gui_config._TutorialConfig.getSceneID

- Kind: method
- Signature: (self, guiPage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._TutorialConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guiPage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/gui_config.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.gui_config._TutorialConfig.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.gui_config._TutorialConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/gui_config.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.gui_config._getEnumValueByName

- Kind: function
- Signature: (name, enum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "enum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/gui_config.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.gui_config._listToBitmask

- Kind: function
- Signature: (flagNamesList, flagsEnum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "flagNamesList", 
      "flagsEnum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/gui_config.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.gui_config._readConfig

- Kind: function
- Signature: (ctx, root, parentTag, childTag, itemClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "ctx", 
      "root", 
      "parentTag", 
      "childTag", 
      "itemClass"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/gui_config.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.gui_config.clearConfig

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/gui_config.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.gui_config.getitem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getitem(a, b) -- Same as a[b].

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getitem(a, b) -- Same as a[b].", 
    "kind": "native_callable"
  }
}

### tutorial.doc_loader.gui_config.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### tutorial.doc_loader.gui_config.readConfig

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "path", 
      "forced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/tutorial/doc_loader/gui_config.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.gui_config.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### tutorial.doc_loader.gui_config.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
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

- 2026-12-17T13:13:46Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 32 relationships.
