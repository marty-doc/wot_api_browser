# Static script analysis

- Source: scripts/client/cgf_components/pbs_components.pyc
- Source type: loose
- Package: 
- SHA-1: 150c20379fb14cff2bc72651dc0847281c280187
- Status: **BYTECODE_DECOMPILED**
- Module: pbs_components

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- PostBattleBoardComponent — class (line 7)
  - Bases: object
  - Decorators: Name(id='registerComponent', ctx=Load())
- PostBattleBoardComponent.editorTitle — assignment (line 10)
- PostBattleBoardComponent.serialName — assignment (line 11)
- PostBattleBoardComponent.domain — assignment (line 12)
- PostBattleSystem — class (line 15)
  - Bases: CGF.System
- PostBattleSystem.PostBattleActivated — assignment (line 16)
- PostBattleSystem.PostBattleIterate — assignment (line 17)
- PostBattleSystem.Reactions — assignment (line 18)
- PostBattleSystem.update — method (line 20)
  - Arguments: self
- PostBattleSystem.__init__ — method (line 24)
  - Arguments: self
- PostBattleSystem.onAdded — method (line 29)
  - Arguments: self; dynamicComp
- PostBattleSystem.applyArenaImage — method (line 33)
  - Arguments: self; mapImageName
- PostBattleSystem.applyArenaImage.postBattleIterate — assignment (line 35)

## Imports and inheritance

- pbs_components -> __future__ (IMPORTS, line 2)
- pbs_components -> CGF (IMPORTS, line 3)
- pbs_components -> GenericComponents (IMPORTS, line 4)
- pbs_components -> cgf_script.registration (IMPORTS, line 5)
- pbs_components.PostBattleBoardComponent -> object (INHERITS, line 7)
- pbs_components.PostBattleSystem -> CGF.System (INHERITS, line 15)

## Function and method calls

- PostBattleSystem -> CGF.ActivateReaction (line 16)
- PostBattleSystem -> CGF.ReactRw (line 16)
- PostBattleSystem -> CGF.Rw (line 16)
- PostBattleSystem -> CGF.IterateReaction (line 17)
- PostBattleSystem -> CGF.Rw (line 17)
- PostBattleSystem -> CGF.Has (line 17)
- PostBattleSystem -> CGF.Reactions (line 18)
- PostBattleSystem.update -> self.reaction (line 21)
- PostBattleSystem.update -> self.onAdded (line 22)
- PostBattleSystem.__init__ -> super().__init__ (line 25)
- PostBattleSystem.__init__ -> super (line 25)
- PostBattleSystem.onAdded -> dynamicComp.setMaterialDiffuseMap (line 31)
- PostBattleSystem.applyArenaImage -> self.reaction (line 35)
- PostBattleSystem.applyArenaImage -> dynamicComp.setMaterialDiffuseMap (line 37)

## Attribute access

- CGF.Domain.ClientEditor [LOAD] (line 12)
- CGF.Domain [LOAD] (line 12)
- CGF.ActivateReaction [LOAD] (line 16)
- CGF.ReactRw [LOAD] (line 16)
- CGF.Rw [LOAD] (line 16)
- GenericComponents.DynamicModelComponent [LOAD] (line 16)
- CGF.IterateReaction [LOAD] (line 17)
- CGF.ActiveOnly [LOAD] (line 17)
- CGF.Rw [LOAD] (line 17)
- GenericComponents.DynamicModelComponent [LOAD] (line 17)
- CGF.Has [LOAD] (line 17)
- CGF.Reactions [LOAD] (line 18)
- self.reaction [LOAD] (line 21)
- self.PostBattleActivated [LOAD] (line 21)
- self.onAdded [LOAD] (line 22)
- super().__init__ [LOAD] (line 25)
- self._lastWrittenMapImage [STORE] (line 26)
- self._lastWrittenMapImage [LOAD] (line 30)
- dynamicComp.setMaterialDiffuseMap [LOAD] (line 31)
- self._lastWrittenMapImage [LOAD] (line 31)
- self._lastWrittenMapImage [STORE] (line 34)
- self.reaction [LOAD] (line 35)
- self.PostBattleIterate [LOAD] (line 35)
- dynamicComp.setMaterialDiffuseMap [LOAD] (line 37)

## Control flow and exception handling

- FOR in PostBattleSystem.update (line 21)
- ATTRIBUTE_ASSIGNMENT in PostBattleSystem.__init__ (line 26)
- RETURN in PostBattleSystem.__init__ (line 27)
- IF in PostBattleSystem.onAdded (line 30)
- ATTRIBUTE_ASSIGNMENT in PostBattleSystem.applyArenaImage (line 34)
- FOR in PostBattleSystem.applyArenaImage (line 36)

## Name references

- CGF in PostBattleBoardComponent (line 12)
- CGF in PostBattleSystem (line 16)
- CGF in PostBattleSystem (line 16)
- PostBattleBoardComponent in PostBattleSystem (line 16)
- CGF in PostBattleSystem (line 16)
- GenericComponents in PostBattleSystem (line 16)
- CGF in PostBattleSystem (line 17)
- CGF in PostBattleSystem (line 17)
- CGF in PostBattleSystem (line 17)
- GenericComponents in PostBattleSystem (line 17)
- CGF in PostBattleSystem (line 17)
- PostBattleBoardComponent in PostBattleSystem (line 17)
- CGF in PostBattleSystem (line 18)
- PostBattleActivated in PostBattleSystem (line 18)
- PostBattleIterate in PostBattleSystem (line 18)
- self in PostBattleSystem.update (line 21)
- self in PostBattleSystem.update (line 21)
- self in PostBattleSystem.update (line 22)
- dynamicComp in PostBattleSystem.update (line 22)
- super in PostBattleSystem.__init__ (line 25)
- PostBattleSystem in PostBattleSystem.__init__ (line 25)
- self in PostBattleSystem.__init__ (line 25)
- args in PostBattleSystem.__init__ (line 25)
- self in PostBattleSystem.__init__ (line 26)
- None in PostBattleSystem.__init__ (line 26)
- self in PostBattleSystem.onAdded (line 30)
- dynamicComp in PostBattleSystem.onAdded (line 31)
- self in PostBattleSystem.onAdded (line 31)
- self in PostBattleSystem.applyArenaImage (line 34)
- mapImageName in PostBattleSystem.applyArenaImage (line 34)
- self in PostBattleSystem.applyArenaImage (line 35)
- self in PostBattleSystem.applyArenaImage (line 35)
- postBattleIterate in PostBattleSystem.applyArenaImage (line 36)
- dynamicComp in PostBattleSystem.applyArenaImage (line 37)
- mapImageName in PostBattleSystem.applyArenaImage (line 37)
