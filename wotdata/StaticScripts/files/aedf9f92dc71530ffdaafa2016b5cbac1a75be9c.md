# Static script analysis

- Source: scripts/client/gui/impl/lobby/crew/tooltips/skill_untrained_tooltip.pyc
- Source type: loose
- Package: 
- SHA-1: 16f9e59b499e2f5481f3da38e4472eae067b851d
- Status: **BYTECODE_DECOMPILED**
- Module: skill_untrained_tooltip

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- SkillUntrainedTooltip — class (line 6)
  - Bases: ViewImpl
- SkillUntrainedTooltip.__init__ — method (line 8)
  - Arguments: self
- SkillUntrainedTooltip.__init__.settings — assignment (line 9)

## Imports and inheritance

- skill_untrained_tooltip -> frameworks.wulf (IMPORTS, line 2)
- skill_untrained_tooltip -> gui.impl.gen (IMPORTS, line 3)
- skill_untrained_tooltip -> gui.impl.pub (IMPORTS, line 4)
- skill_untrained_tooltip.SkillUntrainedTooltip -> ViewImpl (INHERITS, line 6)

## Function and method calls

- SkillUntrainedTooltip.__init__ -> ViewSettings (line 9)
- SkillUntrainedTooltip.__init__ -> R.views.lobby.crew.tooltips.SkillUntrainedTooltip (line 9)
- SkillUntrainedTooltip.__init__ -> ViewModel (line 9)
- SkillUntrainedTooltip.__init__ -> super().__init__ (line 10)
- SkillUntrainedTooltip.__init__ -> super (line 10)

## Attribute access

- R.views.lobby.crew.tooltips.SkillUntrainedTooltip [LOAD] (line 9)
- R.views.lobby.crew.tooltips [LOAD] (line 9)
- R.views.lobby.crew [LOAD] (line 9)
- R.views.lobby [LOAD] (line 9)
- R.views [LOAD] (line 9)
- super().__init__ [LOAD] (line 10)

## Control flow and exception handling


## Name references

- ViewSettings in SkillUntrainedTooltip.__init__ (line 9)
- R in SkillUntrainedTooltip.__init__ (line 9)
- ViewModel in SkillUntrainedTooltip.__init__ (line 9)
- super in SkillUntrainedTooltip.__init__ (line 10)
- SkillUntrainedTooltip in SkillUntrainedTooltip.__init__ (line 10)
- self in SkillUntrainedTooltip.__init__ (line 10)
- settings in SkillUntrainedTooltip.__init__ (line 10)
