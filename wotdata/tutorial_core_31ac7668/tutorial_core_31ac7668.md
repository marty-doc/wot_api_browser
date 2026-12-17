# tutorial.core runtime API

- Module: tutorial.core
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:44Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### tutorial.core

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "Event", 
    "GlobalStorage", 
    "INITIAL_FLAG", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "Tutorial", 
    "absolute_import", 
    "clearTutorialProxy", 
    "createTutorialElement", 
    "doc_loader", 
    "g_tutorialWeaver", 
    "partial", 
    "setTutorialProxy", 
    "states", 
    "summary", 
    "weakref"
  ]
}

### tutorial.core.GlobalStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_GlobalStorage__default", 
    "_GlobalStorage__storage", 
    "all", 
    "attribute", 
    "clearFlags", 
    "getValue", 
    "onSetValue", 
    "setFlags", 
    "setValue", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.core.GlobalStorage.all

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.GlobalStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.GlobalStorage.clearFlags

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.GlobalStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.GlobalStorage.getValue

- Kind: method
- Signature: (cls, attribute)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.GlobalStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "attribute"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.GlobalStorage.setFlags

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.GlobalStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.GlobalStorage.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.GlobalStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "attribute", 
      "value", 
      "showImmediately"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.GlobalStorage.value

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.GlobalStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.INITIAL_FLAG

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

### tutorial.core.LOG_DEBUG

- Kind: function
- Signature: (msg, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/logger.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### tutorial.core.LOG_ERROR

- Kind: function
- Signature: (msg, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/logger.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### tutorial.core.LOG_WARNING

- Kind: function
- Signature: (msg, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/logger.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### tutorial.core.Tutorial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_Tutorial__clearNewStateImmediateTickCallback", 
    "_Tutorial__newStateImmediateTick", 
    "_Tutorial__onGUIInput", 
    "_Tutorial__onGUILoaded", 
    "_Tutorial__onItemFound", 
    "_Tutorial__onItemLost", 
    "_Tutorial__onPageChanging", 
    "_Tutorial__onViewDisposed", 
    "_Tutorial__onViewLoaded", 
    "_Tutorial__resolveInitialChapter", 
    "_Tutorial__tick", 
    "_Tutorial__timeLoop", 
    "_Tutorial__tryRunFirstState", 
    "evaluateState", 
    "getBonuses", 
    "getCache", 
    "getChapterData", 
    "getChapterFunctionalContext", 
    "getControlsFactory", 
    "getDescriptor", 
    "getFirstElementOfTop", 
    "getFlags", 
    "getFunctionalScene", 
    "getGUIProxy", 
    "getID", 
    "getNextScene", 
    "getSettings", 
    "getSoundPlayer", 
    "getVars", 
    "goToNextChapter", 
    "invalidateFlags", 
    "isAllowedToFight", 
    "isEffectTriggered", 
    "isStopped", 
    "loadCurrentChapter", 
    "refuse", 
    "reload", 
    "removeEffectsInQueue", 
    "restart", 
    "run", 
    "setEffectTriggered", 
    "setFunctionalScene", 
    "setState", 
    "startBattle", 
    "stop", 
    "storeEffectsInQueue", 
    "unlockState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.core.Tutorial._Tutorial__clearNewStateImmediateTickCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial._Tutorial__newStateImmediateTick

- Kind: method
- Signature: (self, currentStateTick)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentStateTick"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial._Tutorial__onGUIInput

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial._Tutorial__onGUILoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial._Tutorial__onItemFound

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial._Tutorial__onItemLost

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial._Tutorial__onPageChanging

- Kind: method
- Signature: (self, sceneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial._Tutorial__onViewDisposed

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial._Tutorial__onViewLoaded

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 656, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial._Tutorial__resolveInitialChapter

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial._Tutorial__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial._Tutorial__timeLoop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial._Tutorial__tryRunFirstState

- Kind: method
- Signature: (self, nextFlag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nextFlag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.evaluateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.getChapterData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.getChapterFunctionalContext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.getControlsFactory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.getFirstElementOfTop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.getFunctionalScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.getGUIProxy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.getNextScene

- Kind: method
- Signature: (self, sceneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.getSoundPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.getVars

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.goToNextChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.invalidateFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.isAllowedToFight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.isEffectTriggered

- Kind: method
- Signature: (self, effectID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.isStopped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.loadCurrentChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "initial"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.refuse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.removeEffectsInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.restart

- Kind: method
- Signature: (self, dispatcher, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dispatcher", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.run

- Kind: method
- Signature: (self, dispatcher, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dispatcher", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.setEffectTriggered

- Kind: method
- Signature: (self, effectID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.setFunctionalScene

- Kind: method
- Signature: (self, scene)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scene"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.setState

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.startBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "finished"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.storeEffectsInQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "effects", 
      "benefit", 
      "isGlobal"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.Tutorial.unlockState

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/core.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.clearTutorialProxy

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
    "filename": "scripts/client/tutorial/control/__init__.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.core.createTutorialElement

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

### tutorial.core.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.core.setTutorialProxy

- Kind: function
- Signature: (tutorial)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tutorial"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/__init__.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- tutorial.core.GlobalStorage — DECLARES_METHOD → tutorial.core.GlobalStorage.all (Runtime class dictionary)
- tutorial.core.GlobalStorage — DECLARES_METHOD → tutorial.core.GlobalStorage.clearFlags (Runtime class dictionary)
- tutorial.core.GlobalStorage — DECLARES_METHOD → tutorial.core.GlobalStorage.getValue (Runtime class dictionary)
- tutorial.core.GlobalStorage — DECLARES_METHOD → tutorial.core.GlobalStorage.setFlags (Runtime class dictionary)
- tutorial.core.GlobalStorage — DECLARES_METHOD → tutorial.core.GlobalStorage.setValue (Runtime class dictionary)
- tutorial.core.GlobalStorage — DECLARES_METHOD → tutorial.core.GlobalStorage.value (Runtime class dictionary)
- tutorial.core.GlobalStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.core.INITIAL_FLAG — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial._Tutorial__clearNewStateImmediateTickCallback (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial._Tutorial__newStateImmediateTick (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial._Tutorial__onGUIInput (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial._Tutorial__onGUILoaded (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial._Tutorial__onItemFound (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial._Tutorial__onItemLost (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial._Tutorial__onPageChanging (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial._Tutorial__onViewDisposed (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial._Tutorial__onViewLoaded (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial._Tutorial__resolveInitialChapter (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial._Tutorial__tick (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial._Tutorial__timeLoop (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial._Tutorial__tryRunFirstState (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.evaluateState (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.getBonuses (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.getCache (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.getChapterData (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.getChapterFunctionalContext (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.getControlsFactory (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.getDescriptor (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.getFirstElementOfTop (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.getFlags (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.getFunctionalScene (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.getGUIProxy (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.getID (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.getNextScene (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.getSettings (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.getSoundPlayer (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.getVars (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.goToNextChapter (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.invalidateFlags (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.isAllowedToFight (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.isEffectTriggered (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.isStopped (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.loadCurrentChapter (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.refuse (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.reload (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.removeEffectsInQueue (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.restart (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.run (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.setEffectTriggered (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.setFunctionalScene (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.setState (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.startBattle (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.stop (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.storeEffectsInQueue (Runtime class dictionary)
- tutorial.core.Tutorial — DECLARES_METHOD → tutorial.core.Tutorial.unlockState (Runtime class dictionary)
- tutorial.core.Tutorial — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.core.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.core — IMPORTS → BigWorld (Runtime module namespace reference)
- tutorial.core — IMPORTS → Event (Runtime module namespace reference)
- tutorial.core — IMPORTS → tutorial.control.states (Runtime module namespace reference)
- tutorial.core — IMPORTS → tutorial.control.summary (Runtime module namespace reference)
- tutorial.core — IMPORTS → tutorial.doc_loader (Runtime module namespace reference)
- tutorial.core — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:44Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 63 relationships.
