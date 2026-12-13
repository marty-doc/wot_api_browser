# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/loadout/crew/perk_model.pyc
- Source type: loose
- Package: 
- SHA-1: 0760f2321e312d953e048f06899bb5dd746b4dec
- Status: **BYTECODE_DECOMPILED**
- Module: perk_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- PerkModel — class (line 4)
  - Bases: ViewModel
- PerkModel.__slots__ — assignment (line 5)
- PerkModel.NEW_STATE — assignment (line 6)
- PerkModel.FREE_STATE — assignment (line 7)
- PerkModel.LEARNING_STATE — assignment (line 8)
- PerkModel.LEARNED_STATE — assignment (line 9)
- PerkModel.IRRELEVANT_STATE — assignment (line 10)
- PerkModel.__init__ — method (line 12)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=0)
- PerkModel.getName — method (line 15)
  - Arguments: self
- PerkModel.setName — method (line 18)
  - Arguments: self; value
- PerkModel.getState — method (line 21)
  - Arguments: self
- PerkModel.setState — method (line 24)
  - Arguments: self; value
- PerkModel._initialize — method (line 27)
  - Arguments: self

## Imports and inheritance

- perk_model -> frameworks.wulf (IMPORTS, line 2)
- perk_model.PerkModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- PerkModel.__init__ -> super().__init__ (line 13)
- PerkModel.__init__ -> super (line 13)
- PerkModel.getName -> self._getString (line 16)
- PerkModel.setName -> self._setString (line 19)
- PerkModel.getState -> self._getString (line 22)
- PerkModel.setState -> self._setString (line 25)
- PerkModel._initialize -> super()._initialize (line 28)
- PerkModel._initialize -> super (line 28)
- PerkModel._initialize -> self._addStringProperty (line 29)
- PerkModel._initialize -> self._addStringProperty (line 30)

## Attribute access

- super().__init__ [LOAD] (line 13)
- self._getString [LOAD] (line 16)
- self._setString [LOAD] (line 19)
- self._getString [LOAD] (line 22)
- self._setString [LOAD] (line 25)
- super()._initialize [LOAD] (line 28)
- self._addStringProperty [LOAD] (line 29)
- self._addStringProperty [LOAD] (line 30)

## Control flow and exception handling

- RETURN in PerkModel.getName (line 16)
- RETURN in PerkModel.getState (line 22)

## Name references

- super in PerkModel.__init__ (line 13)
- PerkModel in PerkModel.__init__ (line 13)
- self in PerkModel.__init__ (line 13)
- properties in PerkModel.__init__ (line 13)
- commands in PerkModel.__init__ (line 13)
- self in PerkModel.getName (line 16)
- self in PerkModel.setName (line 19)
- value in PerkModel.setName (line 19)
- self in PerkModel.getState (line 22)
- self in PerkModel.setState (line 25)
- value in PerkModel.setState (line 25)
- super in PerkModel._initialize (line 28)
- PerkModel in PerkModel._initialize (line 28)
- self in PerkModel._initialize (line 28)
- self in PerkModel._initialize (line 29)
- self in PerkModel._initialize (line 30)
