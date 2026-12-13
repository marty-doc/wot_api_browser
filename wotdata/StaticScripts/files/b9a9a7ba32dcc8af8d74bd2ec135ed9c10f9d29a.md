# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/entry_point_view_model.pyc
- Source type: loose
- Package: 
- SHA-1: 4b3116c8f40832f500e96d0aa9c30db2bb779826
- Status: **BYTECODE_DECOMPILED**
- Module: entry_point_view_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- EntryPointViewModel — class (line 4)
  - Bases: ViewModel
- EntryPointViewModel.__slots__ — assignment (line 5)
- EntryPointViewModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=5); Num(n=1)
- EntryPointViewModel.getEventName — method (line 10)
  - Arguments: self
- EntryPointViewModel.setEventName — method (line 13)
  - Arguments: self; value
- EntryPointViewModel.getIsEnabled — method (line 16)
  - Arguments: self
- EntryPointViewModel.setIsEnabled — method (line 19)
  - Arguments: self; value
- EntryPointViewModel.getBoxesCount — method (line 22)
  - Arguments: self
- EntryPointViewModel.setBoxesCount — method (line 25)
  - Arguments: self; value
- EntryPointViewModel.getHasNew — method (line 28)
  - Arguments: self
- EntryPointViewModel.setHasNew — method (line 31)
  - Arguments: self; value
- EntryPointViewModel.getEventExpireTime — method (line 34)
  - Arguments: self
- EntryPointViewModel.setEventExpireTime — method (line 37)
  - Arguments: self; value
- EntryPointViewModel._initialize — method (line 40)
  - Arguments: self

## Imports and inheritance

- entry_point_view_model -> frameworks.wulf (IMPORTS, line 2)
- entry_point_view_model.EntryPointViewModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- EntryPointViewModel.__init__ -> super().__init__ (line 8)
- EntryPointViewModel.__init__ -> super (line 8)
- EntryPointViewModel.getEventName -> self._getString (line 11)
- EntryPointViewModel.setEventName -> self._setString (line 14)
- EntryPointViewModel.getIsEnabled -> self._getBool (line 17)
- EntryPointViewModel.setIsEnabled -> self._setBool (line 20)
- EntryPointViewModel.getBoxesCount -> self._getNumber (line 23)
- EntryPointViewModel.setBoxesCount -> self._setNumber (line 26)
- EntryPointViewModel.getHasNew -> self._getBool (line 29)
- EntryPointViewModel.setHasNew -> self._setBool (line 32)
- EntryPointViewModel.getEventExpireTime -> self._getNumber (line 35)
- EntryPointViewModel.setEventExpireTime -> self._setNumber (line 38)
- EntryPointViewModel._initialize -> super()._initialize (line 41)
- EntryPointViewModel._initialize -> super (line 41)
- EntryPointViewModel._initialize -> self._addStringProperty (line 42)
- EntryPointViewModel._initialize -> self._addBoolProperty (line 43)
- EntryPointViewModel._initialize -> self._addNumberProperty (line 44)
- EntryPointViewModel._initialize -> self._addBoolProperty (line 45)
- EntryPointViewModel._initialize -> self._addNumberProperty (line 46)
- EntryPointViewModel._initialize -> self._addCommand (line 47)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getString [LOAD] (line 11)
- self._setString [LOAD] (line 14)
- self._getBool [LOAD] (line 17)
- self._setBool [LOAD] (line 20)
- self._getNumber [LOAD] (line 23)
- self._setNumber [LOAD] (line 26)
- self._getBool [LOAD] (line 29)
- self._setBool [LOAD] (line 32)
- self._getNumber [LOAD] (line 35)
- self._setNumber [LOAD] (line 38)
- super()._initialize [LOAD] (line 41)
- self._addStringProperty [LOAD] (line 42)
- self._addBoolProperty [LOAD] (line 43)
- self._addNumberProperty [LOAD] (line 44)
- self._addBoolProperty [LOAD] (line 45)
- self._addNumberProperty [LOAD] (line 46)
- self.onEntryClick [STORE] (line 47)
- self._addCommand [LOAD] (line 47)

## Control flow and exception handling

- RETURN in EntryPointViewModel.getEventName (line 11)
- RETURN in EntryPointViewModel.getIsEnabled (line 17)
- RETURN in EntryPointViewModel.getBoxesCount (line 23)
- RETURN in EntryPointViewModel.getHasNew (line 29)
- RETURN in EntryPointViewModel.getEventExpireTime (line 35)
- ATTRIBUTE_ASSIGNMENT in EntryPointViewModel._initialize (line 47)

## Name references

- super in EntryPointViewModel.__init__ (line 8)
- EntryPointViewModel in EntryPointViewModel.__init__ (line 8)
- self in EntryPointViewModel.__init__ (line 8)
- properties in EntryPointViewModel.__init__ (line 8)
- commands in EntryPointViewModel.__init__ (line 8)
- self in EntryPointViewModel.getEventName (line 11)
- self in EntryPointViewModel.setEventName (line 14)
- value in EntryPointViewModel.setEventName (line 14)
- self in EntryPointViewModel.getIsEnabled (line 17)
- self in EntryPointViewModel.setIsEnabled (line 20)
- value in EntryPointViewModel.setIsEnabled (line 20)
- self in EntryPointViewModel.getBoxesCount (line 23)
- self in EntryPointViewModel.setBoxesCount (line 26)
- value in EntryPointViewModel.setBoxesCount (line 26)
- self in EntryPointViewModel.getHasNew (line 29)
- self in EntryPointViewModel.setHasNew (line 32)
- value in EntryPointViewModel.setHasNew (line 32)
- self in EntryPointViewModel.getEventExpireTime (line 35)
- self in EntryPointViewModel.setEventExpireTime (line 38)
- value in EntryPointViewModel.setEventExpireTime (line 38)
- super in EntryPointViewModel._initialize (line 41)
- EntryPointViewModel in EntryPointViewModel._initialize (line 41)
- self in EntryPointViewModel._initialize (line 41)
- self in EntryPointViewModel._initialize (line 42)
- self in EntryPointViewModel._initialize (line 43)
- False in EntryPointViewModel._initialize (line 43)
- self in EntryPointViewModel._initialize (line 44)
- self in EntryPointViewModel._initialize (line 45)
- False in EntryPointViewModel._initialize (line 45)
- self in EntryPointViewModel._initialize (line 46)
- self in EntryPointViewModel._initialize (line 47)
- self in EntryPointViewModel._initialize (line 47)
