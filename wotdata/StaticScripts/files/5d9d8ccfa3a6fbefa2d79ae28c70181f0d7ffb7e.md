# Static script analysis

- Source: scripts/client/messenger/gui/Scaleform/view/lobby/BaseContactView.pyc
- Source type: loose
- Package: 
- SHA-1: 10dacdb9311a0c18bcdf269c76f1bd19e4e230e6
- Status: **BYTECODE_DECOMPILED**
- Module: BaseContactView

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BaseContactView — class (line 6)
  - Bases: BaseContactViewMeta
- BaseContactView.onCancel — method (line 8)
  - Arguments: self
- BaseContactView._populate — method (line 11)
  - Arguments: self
- BaseContactView._getInitDataObject — method (line 15)
  - Arguments: self
- BaseContactView._getDefaultInitData — method (line 19)
  - Arguments: self; mainLbl; btOkLbl; btnCancelLbl; btOkTooltip; btnCancelTooltip

## Imports and inheritance

- BaseContactView -> __future__ (IMPORTS, line 2)
- BaseContactView -> debug_utils (IMPORTS, line 3)
- BaseContactView -> messenger.gui.Scaleform.meta.BaseContactViewMeta (IMPORTS, line 4)
- BaseContactView.BaseContactView -> BaseContactViewMeta (INHERITS, line 6)

## Function and method calls

- BaseContactView._populate -> super()._populate (line 12)
- BaseContactView._populate -> super (line 12)
- BaseContactView._populate -> self.as_setInitDataS (line 13)
- BaseContactView._populate -> self._getInitDataObject (line 13)
- BaseContactView._getInitDataObject -> LOG_ERROR (line 16)
- BaseContactView._getInitDataObject -> self._getDefaultInitData (line 17)

## Attribute access

- super()._populate [LOAD] (line 12)
- self.as_setInitDataS [LOAD] (line 13)
- self._getInitDataObject [LOAD] (line 13)
- self._getDefaultInitData [LOAD] (line 17)

## Control flow and exception handling

- RETURN in BaseContactView._getInitDataObject (line 17)
- RETURN in BaseContactView._getDefaultInitData (line 20)

## Name references

- super in BaseContactView._populate (line 12)
- BaseContactView in BaseContactView._populate (line 12)
- self in BaseContactView._populate (line 12)
- self in BaseContactView._populate (line 13)
- self in BaseContactView._populate (line 13)
- LOG_ERROR in BaseContactView._getInitDataObject (line 16)
- self in BaseContactView._getInitDataObject (line 17)
- btOkLbl in BaseContactView._getDefaultInitData (line 20)
- btnCancelLbl in BaseContactView._getDefaultInitData (line 21)
- mainLbl in BaseContactView._getDefaultInitData (line 22)
- btOkTooltip in BaseContactView._getDefaultInitData (line 23)
- btnCancelTooltip in BaseContactView._getDefaultInitData (line 24)
