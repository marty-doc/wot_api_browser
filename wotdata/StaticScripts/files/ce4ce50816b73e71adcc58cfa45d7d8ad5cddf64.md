# Static script analysis

- Source: scripts/client/hangar_selectable_objects/interfaces.py
- Source type: loose
- Package: 
- SHA-1: 961d46ce522f51b5565a0306ccf84499752e9fa4
- Status: **SOURCE_PARSED**
- Module: interfaces

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ISelectableObject — class (line 4)
  - Bases: object
- ISelectableObject.__init__ — method (line 6)
  - Arguments: self
- ISelectableObject.enabled — property (line 13)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ISelectableObject.setEnable — method (line 17)
  - Arguments: self; enabled
- ISelectableObject.setHighlight — method (line 20)
  - Arguments: self; show
- ISelectableObject.onMouseDown — method (line 23)
  - Arguments: self
- ISelectableObject.onMouseUp — method (line 26)
  - Arguments: self
- ISelectableObject.onMouseClick — method (line 29)
  - Arguments: self
- ISelectableLogic — class (line 33)
  - Bases: object
- ISelectableLogic.__slots__ — assignment (line 34)
- ISelectableLogic.init — method (line 36)
  - Arguments: self; callback
  - Defaults: Name(id='None', ctx=Load())
- ISelectableLogic.fini — method (line 39)
  - Arguments: self
- ISelectableLogic._onMouseEnter — method (line 42)
  - Arguments: self; entity
- ISelectableLogic._onMouseExit — method (line 45)
  - Arguments: self; entity
- ISelectableLogic._onMouseDown — method (line 48)
  - Arguments: self
- ISelectableLogic._onMouseUp — method (line 51)
  - Arguments: self
- ISelectableLogic._onNotifyCursorOver3dScene — method (line 54)
  - Arguments: self; isCursorOver3dScene
- ISelectableLogic._filterEntity — method (line 57)
  - Arguments: self; entity
- ISelectableLogicCallback — class (line 61)
  - Bases: object
- ISelectableLogicCallback.onHighlight3DEntity — method (line 63)
  - Arguments: self; entity
- ISelectableLogicCallback.onFade3DEntity — method (line 66)
  - Arguments: self; entity

## Imports and inheritance

- interfaces.ISelectableObject -> object (INHERITS, line 4)
- interfaces.ISelectableLogic -> object (INHERITS, line 33)
- interfaces.ISelectableLogicCallback -> object (INHERITS, line 61)

## Function and method calls

- ISelectableObject.__init__ -> super().__init__ (line 7)
- ISelectableObject.__init__ -> super (line 7)
- ISelectableObject.__init__ -> hasattr (line 8)
- ISelectableObject.__init__ -> hasattr (line 10)

## Attribute access

- super().__init__ [LOAD] (line 7)
- self.selectionId [STORE] (line 9)
- self.mouseOverSoundName [STORE] (line 11)

## Control flow and exception handling

- IF in ISelectableObject.__init__ (line 8)
- ATTRIBUTE_ASSIGNMENT in ISelectableObject.__init__ (line 9)
- IF in ISelectableObject.__init__ (line 10)
- ATTRIBUTE_ASSIGNMENT in ISelectableObject.__init__ (line 11)
- RAISE in ISelectableObject.enabled (line 15)
- RAISE in ISelectableObject.setEnable (line 18)
- RAISE in ISelectableObject.setHighlight (line 21)
- RAISE in ISelectableLogic.init (line 37)
- RAISE in ISelectableLogic.fini (line 40)
- RAISE in ISelectableLogic._onMouseEnter (line 43)
- RAISE in ISelectableLogic._onMouseExit (line 46)
- RAISE in ISelectableLogic._onMouseDown (line 49)
- RAISE in ISelectableLogic._onMouseUp (line 52)
- RAISE in ISelectableLogic._onNotifyCursorOver3dScene (line 55)
- RAISE in ISelectableLogic._filterEntity (line 58)
- RAISE in ISelectableLogicCallback.onHighlight3DEntity (line 64)
- RAISE in ISelectableLogicCallback.onFade3DEntity (line 67)

## Name references

- super in ISelectableObject.__init__ (line 7)
- ISelectableObject in ISelectableObject.__init__ (line 7)
- self in ISelectableObject.__init__ (line 7)
- hasattr in ISelectableObject.__init__ (line 8)
- self in ISelectableObject.__init__ (line 8)
- self in ISelectableObject.__init__ (line 9)
- hasattr in ISelectableObject.__init__ (line 10)
- self in ISelectableObject.__init__ (line 10)
- self in ISelectableObject.__init__ (line 11)
- NotImplementedError in ISelectableObject.enabled (line 15)
- NotImplementedError in ISelectableObject.setEnable (line 18)
- NotImplementedError in ISelectableObject.setHighlight (line 21)
- NotImplementedError in ISelectableLogic.init (line 37)
- NotImplementedError in ISelectableLogic.fini (line 40)
- NotImplementedError in ISelectableLogic._onMouseEnter (line 43)
- NotImplementedError in ISelectableLogic._onMouseExit (line 46)
- NotImplementedError in ISelectableLogic._onMouseDown (line 49)
- NotImplementedError in ISelectableLogic._onMouseUp (line 52)
- NotImplementedError in ISelectableLogic._onNotifyCursorOver3dScene (line 55)
- NotImplementedError in ISelectableLogic._filterEntity (line 58)
- NotImplementedError in ISelectableLogicCallback.onHighlight3DEntity (line 64)
- NotImplementedError in ISelectableLogicCallback.onFade3DEntity (line 67)
