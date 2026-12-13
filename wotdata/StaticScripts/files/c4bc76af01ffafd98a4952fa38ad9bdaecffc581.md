# Static script analysis

- Source: scripts/client/battle_royale/gui/impl/gen/view_models/views/battle/views/leave_battle_view_model.pyc
- Source type: loose
- Package: 
- SHA-1: 1545760734c30f28860a8dffab947104a22e39d2
- Status: **BYTECODE_DECOMPILED**
- Module: leave_battle_view_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- LeaveBattleViewModel — class (line 4)
  - Bases: DialogTemplateViewModel
- LeaveBattleViewModel.__slots__ — assignment (line 5)
- LeaveBattleViewModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=6); Num(n=2)
- LeaveBattleViewModel._initialize — method (line 10)
  - Arguments: self

## Imports and inheritance

- leave_battle_view_model -> gui.impl.gen.view_models.views.dialogs.dialog_template_view_model (IMPORTS, line 2)
- leave_battle_view_model.LeaveBattleViewModel -> DialogTemplateViewModel (INHERITS, line 4)

## Function and method calls

- LeaveBattleViewModel.__init__ -> super().__init__ (line 8)
- LeaveBattleViewModel.__init__ -> super (line 8)
- LeaveBattleViewModel._initialize -> super()._initialize (line 11)
- LeaveBattleViewModel._initialize -> super (line 11)

## Attribute access

- super().__init__ [LOAD] (line 8)
- super()._initialize [LOAD] (line 11)

## Control flow and exception handling


## Name references

- super in LeaveBattleViewModel.__init__ (line 8)
- LeaveBattleViewModel in LeaveBattleViewModel.__init__ (line 8)
- self in LeaveBattleViewModel.__init__ (line 8)
- properties in LeaveBattleViewModel.__init__ (line 8)
- commands in LeaveBattleViewModel.__init__ (line 8)
- super in LeaveBattleViewModel._initialize (line 11)
- LeaveBattleViewModel in LeaveBattleViewModel._initialize (line 11)
- self in LeaveBattleViewModel._initialize (line 11)
