# tutorial.core runtime API

- Module: tutorial.core
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:59Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### tutorial.core

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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
  "attribute_count": 17, 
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
  "owner_class": "tutorial.core.GlobalStorage"
}

### tutorial.core.GlobalStorage.clearFlags

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.GlobalStorage"
}

### tutorial.core.GlobalStorage.getValue

- Kind: method
- Signature: (cls, attribute)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.GlobalStorage"
}

### tutorial.core.GlobalStorage.setFlags

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.GlobalStorage"
}

### tutorial.core.GlobalStorage.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.GlobalStorage"
}

### tutorial.core.GlobalStorage.value

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.GlobalStorage"
}

### tutorial.core.INITIAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "callable": true
}

### tutorial.core.LOG_ERROR

- Kind: function
- Signature: (msg, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.core.LOG_WARNING

- Kind: function
- Signature: (msg, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.core.Tutorial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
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
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial._Tutorial__newStateImmediateTick

- Kind: method
- Signature: (self, currentStateTick)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial._Tutorial__onGUIInput

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial._Tutorial__onGUILoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial._Tutorial__onItemFound

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial._Tutorial__onItemLost

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial._Tutorial__onPageChanging

- Kind: method
- Signature: (self, sceneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial._Tutorial__onViewDisposed

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial._Tutorial__onViewLoaded

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial._Tutorial__resolveInitialChapter

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial._Tutorial__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial._Tutorial__timeLoop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial._Tutorial__tryRunFirstState

- Kind: method
- Signature: (self, nextFlag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.evaluateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getChapterData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getChapterFunctionalContext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getControlsFactory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getFirstElementOfTop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getFunctionalScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getGUIProxy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getNextScene

- Kind: method
- Signature: (self, sceneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getSoundPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getVars

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.goToNextChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.invalidateFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.isAllowedToFight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.isEffectTriggered

- Kind: method
- Signature: (self, effectID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.isStopped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.loadCurrentChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.refuse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.removeEffectsInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.restart

- Kind: method
- Signature: (self, dispatcher, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.run

- Kind: method
- Signature: (self, dispatcher, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.setEffectTriggered

- Kind: method
- Signature: (self, effectID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.setFunctionalScene

- Kind: method
- Signature: (self, scene)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.setState

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.startBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.storeEffectsInQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.unlockState

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.clearTutorialProxy

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.core.createTutorialElement

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.core.partial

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

### tutorial.core.setTutorialProxy

- Kind: function
- Signature: (tutorial)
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

- 2026-12-13T12:36:59Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 63 relationships.
