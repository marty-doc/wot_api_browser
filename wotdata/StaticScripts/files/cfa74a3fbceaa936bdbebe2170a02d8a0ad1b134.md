# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/lobby/LobbySelectableView.pyc
- Source type: loose
- Package: 
- SHA-1: e92ad5ba26689910c1a9b16540a7c5e425c0d2b0
- Status: **BYTECODE_DECOMPILED**
- Module: LobbySelectableView

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- LobbySelectableView — class (line 6)
  - Bases: LobbySubView; ISelectableLogicCallback
- LobbySelectableView.__init__ — method (line 8)
  - Arguments: self; ctx
  - Defaults: Name(id='None', ctx=Load())
- LobbySelectableView.onHighlight3DEntity — method (line 13)
  - Arguments: self; entity
- LobbySelectableView.onFade3DEntity — method (line 16)
  - Arguments: self; entity
- LobbySelectableView._populate — method (line 19)
  - Arguments: self
- LobbySelectableView._dispose — method (line 23)
  - Arguments: self
- LobbySelectableView._highlight3DEntityAndShowTT — method (line 27)
  - Arguments: self; entity
- LobbySelectableView._fade3DEntityAndHideTT — method (line 30)
  - Arguments: self; entity
- LobbySelectableView._activateSelectableLogic — method (line 33)
  - Arguments: self
- LobbySelectableView._deactivateSelectableLogic — method (line 41)
  - Arguments: self
- LobbySelectableView._createSelectableLogic — method (line 47)
  - Arguments: self

## Imports and inheritance

- LobbySelectableView -> __future__ (IMPORTS, line 2)
- LobbySelectableView -> gui.Scaleform.daapi (IMPORTS, line 3)
- LobbySelectableView -> hangar_selectable_objects (IMPORTS, line 4)
- LobbySelectableView.LobbySelectableView -> LobbySubView (INHERITS, line 6)
- LobbySelectableView.LobbySelectableView -> ISelectableLogicCallback (INHERITS, line 6)

## Function and method calls

- LobbySelectableView.__init__ -> super().__init__ (line 9)
- LobbySelectableView.__init__ -> super (line 9)
- LobbySelectableView.onHighlight3DEntity -> self._highlight3DEntityAndShowTT (line 14)
- LobbySelectableView.onFade3DEntity -> self._fade3DEntityAndHideTT (line 17)
- LobbySelectableView._populate -> super()._populate (line 20)
- LobbySelectableView._populate -> super (line 20)
- LobbySelectableView._populate -> self._activateSelectableLogic (line 21)
- LobbySelectableView._dispose -> self._deactivateSelectableLogic (line 24)
- LobbySelectableView._dispose -> super()._dispose (line 25)
- LobbySelectableView._dispose -> super (line 25)
- LobbySelectableView._activateSelectableLogic -> self._createSelectableLogic (line 37)
- LobbySelectableView._activateSelectableLogic -> self.__selectableLogic.init (line 38)
- LobbySelectableView._deactivateSelectableLogic -> self.__selectableLogic.fini (line 43)
- LobbySelectableView._createSelectableLogic -> HangarSelectableLogic (line 48)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self.__selectableLogic [STORE] (line 10)
- self._highlight3DEntityAndShowTT [LOAD] (line 14)
- self._fade3DEntityAndHideTT [LOAD] (line 17)
- super()._populate [LOAD] (line 20)
- self._activateSelectableLogic [LOAD] (line 21)
- self._deactivateSelectableLogic [LOAD] (line 24)
- super()._dispose [LOAD] (line 25)
- self.__selectableLogic [LOAD] (line 34)
- self.__selectableLogic [STORE] (line 37)
- self._createSelectableLogic [LOAD] (line 37)
- self.__selectableLogic.init [LOAD] (line 38)
- self.__selectableLogic [LOAD] (line 38)
- self.__selectableLogic [LOAD] (line 42)
- self.__selectableLogic.fini [LOAD] (line 43)
- self.__selectableLogic [LOAD] (line 43)
- self.__selectableLogic [STORE] (line 44)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in LobbySelectableView.__init__ (line 10)
- RETURN in LobbySelectableView.__init__ (line 11)
- IF in LobbySelectableView._activateSelectableLogic (line 34)
- RETURN in LobbySelectableView._activateSelectableLogic (line 35)
- ATTRIBUTE_ASSIGNMENT in LobbySelectableView._activateSelectableLogic (line 37)
- RETURN in LobbySelectableView._activateSelectableLogic (line 39)
- IF in LobbySelectableView._deactivateSelectableLogic (line 42)
- ATTRIBUTE_ASSIGNMENT in LobbySelectableView._deactivateSelectableLogic (line 44)
- RETURN in LobbySelectableView._deactivateSelectableLogic (line 45)
- RETURN in LobbySelectableView._createSelectableLogic (line 48)

## Name references

- super in LobbySelectableView.__init__ (line 9)
- LobbySelectableView in LobbySelectableView.__init__ (line 9)
- self in LobbySelectableView.__init__ (line 9)
- ctx in LobbySelectableView.__init__ (line 9)
- self in LobbySelectableView.__init__ (line 10)
- None in LobbySelectableView.__init__ (line 10)
- self in LobbySelectableView.onHighlight3DEntity (line 14)
- entity in LobbySelectableView.onHighlight3DEntity (line 14)
- self in LobbySelectableView.onFade3DEntity (line 17)
- entity in LobbySelectableView.onFade3DEntity (line 17)
- super in LobbySelectableView._populate (line 20)
- LobbySelectableView in LobbySelectableView._populate (line 20)
- self in LobbySelectableView._populate (line 20)
- self in LobbySelectableView._populate (line 21)
- self in LobbySelectableView._dispose (line 24)
- super in LobbySelectableView._dispose (line 25)
- LobbySelectableView in LobbySelectableView._dispose (line 25)
- self in LobbySelectableView._dispose (line 25)
- self in LobbySelectableView._activateSelectableLogic (line 34)
- None in LobbySelectableView._activateSelectableLogic (line 34)
- self in LobbySelectableView._activateSelectableLogic (line 37)
- self in LobbySelectableView._activateSelectableLogic (line 37)
- self in LobbySelectableView._activateSelectableLogic (line 38)
- self in LobbySelectableView._activateSelectableLogic (line 38)
- self in LobbySelectableView._deactivateSelectableLogic (line 42)
- None in LobbySelectableView._deactivateSelectableLogic (line 42)
- self in LobbySelectableView._deactivateSelectableLogic (line 43)
- self in LobbySelectableView._deactivateSelectableLogic (line 44)
- None in LobbySelectableView._deactivateSelectableLogic (line 44)
- HangarSelectableLogic in LobbySelectableView._createSelectableLogic (line 48)
