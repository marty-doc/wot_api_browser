# tutorial.settings runtime API

- Module: tutorial.settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:51Z
- Symbols: 43
- Resources: 0

## Runtime symbols

### tutorial.settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BONUSES_REFS_FILE_PATH", 
    "DOC_DIRECTORY", 
    "INITIAL_FLAG", 
    "SoftException", 
    "TUTORIAL_BATTLE_DISPATCHER", 
    "TUTORIAL_CHAPTER_PARSER", 
    "TUTORIAL_DESCRIPTOR_PARSER", 
    "TUTORIAL_LOBBY_DISPATCHER", 
    "TUTORIAL_SETTINGS", 
    "TUTORIAL_VERSION", 
    "_ClassPath", 
    "_SettingsCollection", 
    "_SettingsDesc", 
    "absolute_import", 
    "createSettingsCollection", 
    "createTutorialElement", 
    "namedtuple", 
    "viewitems"
  ]
}

### tutorial.settings.BONUSES_REFS_FILE_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### tutorial.settings.DOC_DIRECTORY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### tutorial.settings.INITIAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CHAPTER_RESOLVED", 
    "GUI_LOADED", 
    "INITIALIZED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.settings.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### tutorial.settings.TUTORIAL_BATTLE_DISPATCHER

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "module", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "clazz", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "args", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "tutorial.settings._ClassPath"
}

### tutorial.settings.TUTORIAL_CHAPTER_PARSER

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "module", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "clazz", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "args", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "tutorial.settings._ClassPath"
}

### tutorial.settings.TUTORIAL_DESCRIPTOR_PARSER

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "module", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "clazz", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "args", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "tutorial.settings._ClassPath"
}

### tutorial.settings.TUTORIAL_LOBBY_DISPATCHER

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "module", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "clazz", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "args", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "tutorial.settings._ClassPath"
}

### tutorial.settings.TUTORIAL_SETTINGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "SALES_TRIGGERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.settings.TUTORIAL_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### tutorial.settings._ClassPath

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ClassPath(module, clazz, args)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "clazz", 
    "module"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### tutorial.settings._ClassPath._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.settings._ClassPath", 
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

### tutorial.settings._ClassPath._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ClassPath object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "tutorial.settings._ClassPath", 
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

### tutorial.settings._ClassPath._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ClassPath object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "tutorial.settings._ClassPath", 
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

### tutorial.settings._ClassPath.args

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._ClassPath"
}

### tutorial.settings._ClassPath.clazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._ClassPath"
}

### tutorial.settings._ClassPath.module

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._ClassPath"
}

### tutorial.settings._SettingsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getSettings", 
    "init"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### tutorial.settings._SettingsCollection.getSettings

- Kind: method
- Signature: (self, settingsID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.settings._SettingsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settingsID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/settings.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.settings._SettingsCollection.init

- Kind: method
- Signature: (self, clazz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.settings._SettingsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clazz"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/settings.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.settings._SettingsDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_SettingsDesc(id, enabled, cacheEnabled, hintsEnabled, findChapterInCache, space, descriptorPath, descriptorParser, reqs, ctrl, gui, dispatcher, exParsers, chapterParser)

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cacheEnabled", 
    "chapterParser", 
    "ctrl", 
    "descriptorParser", 
    "descriptorPath", 
    "dispatcher", 
    "enabled", 
    "exParsers", 
    "findChapterInCache", 
    "gui", 
    "hintsEnabled", 
    "id", 
    "reqs", 
    "space"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### tutorial.settings._SettingsDesc._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.settings._SettingsDesc", 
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

### tutorial.settings._SettingsDesc._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _SettingsDesc object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "tutorial.settings._SettingsDesc", 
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

### tutorial.settings._SettingsDesc._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _SettingsDesc object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "tutorial.settings._SettingsDesc", 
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

### tutorial.settings._SettingsDesc.cacheEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

### tutorial.settings._SettingsDesc.chapterParser

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 13

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

### tutorial.settings._SettingsDesc.ctrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

### tutorial.settings._SettingsDesc.descriptorParser

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

### tutorial.settings._SettingsDesc.descriptorPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

### tutorial.settings._SettingsDesc.dispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 11

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

### tutorial.settings._SettingsDesc.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

### tutorial.settings._SettingsDesc.exParsers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 12

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

### tutorial.settings._SettingsDesc.findChapterInCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

### tutorial.settings._SettingsDesc.gui

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

### tutorial.settings._SettingsDesc.hintsEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

### tutorial.settings._SettingsDesc.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

### tutorial.settings._SettingsDesc.reqs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

### tutorial.settings._SettingsDesc.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

### tutorial.settings.createSettingsCollection

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/settings.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.settings.createTutorialElement

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "classPath", 
      "init"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/settings.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.settings.namedtuple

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

### tutorial.settings.viewitems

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- tutorial.settings.INITIAL_FLAG — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.settings.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- tutorial.settings.TUTORIAL_SETTINGS — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.settings._ClassPath — DECLARES_METHOD → tutorial.settings._ClassPath._asdict (Runtime class dictionary)
- tutorial.settings._ClassPath — DECLARES_METHOD → tutorial.settings._ClassPath._make (Runtime class dictionary)
- tutorial.settings._ClassPath — DECLARES_METHOD → tutorial.settings._ClassPath._replace (Runtime class dictionary)
- tutorial.settings._ClassPath — DECLARES_PROPERTY → tutorial.settings._ClassPath.args (Runtime property descriptor)
- tutorial.settings._ClassPath — DECLARES_PROPERTY → tutorial.settings._ClassPath.clazz (Runtime property descriptor)
- tutorial.settings._ClassPath — DECLARES_PROPERTY → tutorial.settings._ClassPath.module (Runtime property descriptor)
- tutorial.settings._ClassPath — INHERITS → __builtin__.tuple (Runtime class __bases__)
- tutorial.settings._SettingsCollection — DECLARES_METHOD → tutorial.settings._SettingsCollection.getSettings (Runtime class dictionary)
- tutorial.settings._SettingsCollection — DECLARES_METHOD → tutorial.settings._SettingsCollection.init (Runtime class dictionary)
- tutorial.settings._SettingsCollection — INHERITS → __builtin__.dict (Runtime class __bases__)
- tutorial.settings._SettingsDesc — DECLARES_METHOD → tutorial.settings._SettingsDesc._asdict (Runtime class dictionary)
- tutorial.settings._SettingsDesc — DECLARES_METHOD → tutorial.settings._SettingsDesc._make (Runtime class dictionary)
- tutorial.settings._SettingsDesc — DECLARES_METHOD → tutorial.settings._SettingsDesc._replace (Runtime class dictionary)
- tutorial.settings._SettingsDesc — DECLARES_PROPERTY → tutorial.settings._SettingsDesc.cacheEnabled (Runtime property descriptor)
- tutorial.settings._SettingsDesc — DECLARES_PROPERTY → tutorial.settings._SettingsDesc.chapterParser (Runtime property descriptor)
- tutorial.settings._SettingsDesc — DECLARES_PROPERTY → tutorial.settings._SettingsDesc.ctrl (Runtime property descriptor)
- tutorial.settings._SettingsDesc — DECLARES_PROPERTY → tutorial.settings._SettingsDesc.descriptorParser (Runtime property descriptor)
- tutorial.settings._SettingsDesc — DECLARES_PROPERTY → tutorial.settings._SettingsDesc.descriptorPath (Runtime property descriptor)
- tutorial.settings._SettingsDesc — DECLARES_PROPERTY → tutorial.settings._SettingsDesc.dispatcher (Runtime property descriptor)
- tutorial.settings._SettingsDesc — DECLARES_PROPERTY → tutorial.settings._SettingsDesc.enabled (Runtime property descriptor)
- tutorial.settings._SettingsDesc — DECLARES_PROPERTY → tutorial.settings._SettingsDesc.exParsers (Runtime property descriptor)
- tutorial.settings._SettingsDesc — DECLARES_PROPERTY → tutorial.settings._SettingsDesc.findChapterInCache (Runtime property descriptor)
- tutorial.settings._SettingsDesc — DECLARES_PROPERTY → tutorial.settings._SettingsDesc.gui (Runtime property descriptor)
- tutorial.settings._SettingsDesc — DECLARES_PROPERTY → tutorial.settings._SettingsDesc.hintsEnabled (Runtime property descriptor)
- tutorial.settings._SettingsDesc — DECLARES_PROPERTY → tutorial.settings._SettingsDesc.id (Runtime property descriptor)
- tutorial.settings._SettingsDesc — DECLARES_PROPERTY → tutorial.settings._SettingsDesc.reqs (Runtime property descriptor)
- tutorial.settings._SettingsDesc — DECLARES_PROPERTY → tutorial.settings._SettingsDesc.space (Runtime property descriptor)
- tutorial.settings._SettingsDesc — INHERITS → __builtin__.tuple (Runtime class __bases__)
- tutorial.settings — EXPOSES_RUNTIME_INSTANCE → tutorial.settings._ClassPath (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:51Z | runtime_introspection | Read-only REPL inventory: 43 symbols and 35 relationships.
