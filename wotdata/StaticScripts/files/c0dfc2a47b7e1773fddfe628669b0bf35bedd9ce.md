# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/common/missions/weekly_quest_model.pyc
- Source type: loose
- Package: 
- SHA-1: 25f94f51c473240f6c7349982beb8c2ca5963b40
- Status: **BYTECODE_DECOMPILED**
- Module: weekly_quest_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- WeeklyQuestModel — class (line 4)
  - Bases: QuestModel
- WeeklyQuestModel.__slots__ — assignment (line 5)
- WeeklyQuestModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=12); Num(n=0)
- WeeklyQuestModel.getIcon — method (line 10)
  - Arguments: self
- WeeklyQuestModel.setIcon — method (line 13)
  - Arguments: self; value
- WeeklyQuestModel._initialize — method (line 16)
  - Arguments: self

## Imports and inheritance

- weekly_quest_model -> gui.impl.gen.view_models.common.missions.quest_model (IMPORTS, line 2)
- weekly_quest_model.WeeklyQuestModel -> QuestModel (INHERITS, line 4)

## Function and method calls

- WeeklyQuestModel.__init__ -> super().__init__ (line 8)
- WeeklyQuestModel.__init__ -> super (line 8)
- WeeklyQuestModel.getIcon -> self._getString (line 11)
- WeeklyQuestModel.setIcon -> self._setString (line 14)
- WeeklyQuestModel._initialize -> super()._initialize (line 17)
- WeeklyQuestModel._initialize -> super (line 17)
- WeeklyQuestModel._initialize -> self._addStringProperty (line 18)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getString [LOAD] (line 11)
- self._setString [LOAD] (line 14)
- super()._initialize [LOAD] (line 17)
- self._addStringProperty [LOAD] (line 18)

## Control flow and exception handling

- RETURN in WeeklyQuestModel.getIcon (line 11)

## Name references

- super in WeeklyQuestModel.__init__ (line 8)
- WeeklyQuestModel in WeeklyQuestModel.__init__ (line 8)
- self in WeeklyQuestModel.__init__ (line 8)
- properties in WeeklyQuestModel.__init__ (line 8)
- commands in WeeklyQuestModel.__init__ (line 8)
- self in WeeklyQuestModel.getIcon (line 11)
- self in WeeklyQuestModel.setIcon (line 14)
- value in WeeklyQuestModel.setIcon (line 14)
- super in WeeklyQuestModel._initialize (line 17)
- WeeklyQuestModel in WeeklyQuestModel._initialize (line 17)
- self in WeeklyQuestModel._initialize (line 17)
- self in WeeklyQuestModel._initialize (line 18)
