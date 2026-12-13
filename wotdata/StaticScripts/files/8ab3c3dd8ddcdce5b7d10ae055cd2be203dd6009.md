# Static script analysis

- Source: scripts/client/frontline/gui/prb_control/entities/epic_battle_training/actions_validator.pyc
- Source type: loose
- Package: 
- SHA-1: 42188f72160537402f4539b1c88a59bf491c2b3b
- Status: **BYTECODE_DECOMPILED**
- Module: actions_validator

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- TrainingIsLoaded — class (line 8)
  - Bases: BaseActionsValidator
- TrainingIsLoaded._validate — method (line 10)
  - Arguments: self
- TrainingIntroActionsValidator — class (line 16)
  - Bases: ActionsValidatorComposite
- TrainingIntroActionsValidator.__init__ — method (line 18)
  - Arguments: self; entity
- TrainingIntroActionsValidator.__init__.validators — assignment (line 19)
- TrainingActionsValidator — class (line 23)
  - Bases: TrainingIntroActionsValidator
- TrainingActionsValidator.__init__ — method (line 25)
  - Arguments: self; entity

## Imports and inheritance

- actions_validator -> __future__ (IMPORTS, line 2)
- actions_validator -> gui.prb_control.entities.base.actions_validator (IMPORTS, line 3)
- actions_validator -> gui.prb_control.entities.base.legacy.actions_validator (IMPORTS, line 4)
- actions_validator -> gui.prb_control.events_dispatcher (IMPORTS, line 5)
- actions_validator -> gui.prb_control.items (IMPORTS, line 6)
- actions_validator.TrainingIsLoaded -> BaseActionsValidator (INHERITS, line 8)
- actions_validator.TrainingIntroActionsValidator -> ActionsValidatorComposite (INHERITS, line 16)
- actions_validator.TrainingActionsValidator -> TrainingIntroActionsValidator (INHERITS, line 23)

## Function and method calls

- TrainingIsLoaded._validate -> g_eventDispatcher.isEpicTrainingLoaded (line 11)
- TrainingIsLoaded._validate -> ValidationResult (line 12)
- TrainingIsLoaded._validate -> super()._validate (line 13)
- TrainingIsLoaded._validate -> super (line 13)
- TrainingIntroActionsValidator.__init__ -> TrainingIsLoaded (line 19)
- TrainingIntroActionsValidator.__init__ -> super().__init__ (line 20)
- TrainingIntroActionsValidator.__init__ -> super (line 20)
- TrainingActionsValidator.__init__ -> super().__init__ (line 26)
- TrainingActionsValidator.__init__ -> super (line 26)
- TrainingActionsValidator.__init__ -> self.addValidator (line 27)
- TrainingActionsValidator.__init__ -> LegacyVehicleValid (line 27)

## Attribute access

- g_eventDispatcher.isEpicTrainingLoaded [LOAD] (line 11)
- super()._validate [LOAD] (line 13)
- super().__init__ [LOAD] (line 20)
- super().__init__ [LOAD] (line 26)
- self.addValidator [LOAD] (line 27)

## Control flow and exception handling

- IF in TrainingIsLoaded._validate (line 11)
- RETURN in TrainingIsLoaded._validate (line 12)
- RETURN in TrainingIsLoaded._validate (line 13)

## Name references

- g_eventDispatcher in TrainingIsLoaded._validate (line 11)
- ValidationResult in TrainingIsLoaded._validate (line 12)
- False in TrainingIsLoaded._validate (line 12)
- super in TrainingIsLoaded._validate (line 13)
- TrainingIsLoaded in TrainingIsLoaded._validate (line 13)
- self in TrainingIsLoaded._validate (line 13)
- TrainingIsLoaded in TrainingIntroActionsValidator.__init__ (line 19)
- entity in TrainingIntroActionsValidator.__init__ (line 19)
- super in TrainingIntroActionsValidator.__init__ (line 20)
- TrainingIntroActionsValidator in TrainingIntroActionsValidator.__init__ (line 20)
- self in TrainingIntroActionsValidator.__init__ (line 20)
- entity in TrainingIntroActionsValidator.__init__ (line 20)
- validators in TrainingIntroActionsValidator.__init__ (line 20)
- super in TrainingActionsValidator.__init__ (line 26)
- TrainingActionsValidator in TrainingActionsValidator.__init__ (line 26)
- self in TrainingActionsValidator.__init__ (line 26)
- entity in TrainingActionsValidator.__init__ (line 26)
- self in TrainingActionsValidator.__init__ (line 27)
- LegacyVehicleValid in TrainingActionsValidator.__init__ (line 27)
- entity in TrainingActionsValidator.__init__ (line 27)
