# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/skills_by_role.pyc
- Source type: loose
- Package: 
- SHA-1: 072eeb52256f9a1cdcb636e9a361ccf6e061bb75
- Status: **BYTECODE_DECOMPILED**
- Module: skills_by_role

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- SkillsByRole — class (line 4)
  - Bases: ViewModel
- SkillsByRole.__slots__ — assignment (line 5)
- SkillsByRole.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=0)
- SkillsByRole.getRole — method (line 10)
  - Arguments: self
- SkillsByRole.setRole — method (line 13)
  - Arguments: self; value
- SkillsByRole.getSkills — method (line 16)
  - Arguments: self
- SkillsByRole.setSkills — method (line 19)
  - Arguments: self; value
- SkillsByRole.getSkillsType — staticmethod (line 22)
  - Decorators: Name(id='staticmethod', ctx=Load())
- SkillsByRole._initialize — method (line 26)
  - Arguments: self

## Imports and inheritance

- skills_by_role -> frameworks.wulf (IMPORTS, line 2)
- skills_by_role.SkillsByRole -> ViewModel (INHERITS, line 4)

## Function and method calls

- SkillsByRole.__init__ -> super().__init__ (line 8)
- SkillsByRole.__init__ -> super (line 8)
- SkillsByRole.getRole -> self._getString (line 11)
- SkillsByRole.setRole -> self._setString (line 14)
- SkillsByRole.getSkills -> self._getArray (line 17)
- SkillsByRole.setSkills -> self._setArray (line 20)
- SkillsByRole._initialize -> super()._initialize (line 27)
- SkillsByRole._initialize -> super (line 27)
- SkillsByRole._initialize -> self._addStringProperty (line 28)
- SkillsByRole._initialize -> self._addArrayProperty (line 29)
- SkillsByRole._initialize -> Array (line 29)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getString [LOAD] (line 11)
- self._setString [LOAD] (line 14)
- self._getArray [LOAD] (line 17)
- self._setArray [LOAD] (line 20)
- super()._initialize [LOAD] (line 27)
- self._addStringProperty [LOAD] (line 28)
- self._addArrayProperty [LOAD] (line 29)

## Control flow and exception handling

- RETURN in SkillsByRole.getRole (line 11)
- RETURN in SkillsByRole.getSkills (line 17)
- RETURN in SkillsByRole.getSkillsType (line 24)

## Name references

- super in SkillsByRole.__init__ (line 8)
- SkillsByRole in SkillsByRole.__init__ (line 8)
- self in SkillsByRole.__init__ (line 8)
- properties in SkillsByRole.__init__ (line 8)
- commands in SkillsByRole.__init__ (line 8)
- self in SkillsByRole.getRole (line 11)
- self in SkillsByRole.setRole (line 14)
- value in SkillsByRole.setRole (line 14)
- self in SkillsByRole.getSkills (line 17)
- self in SkillsByRole.setSkills (line 20)
- value in SkillsByRole.setSkills (line 20)
- unicode in SkillsByRole.getSkillsType (line 24)
- super in SkillsByRole._initialize (line 27)
- SkillsByRole in SkillsByRole._initialize (line 27)
- self in SkillsByRole._initialize (line 27)
- self in SkillsByRole._initialize (line 28)
- self in SkillsByRole._initialize (line 29)
- Array in SkillsByRole._initialize (line 29)
