# Static script analysis

- Source: scripts/client/comp7_light/skeletons/gui/game_control.pyc
- Source type: loose
- Package: 
- SHA-1: 3ad531c0edb38b4ad9a476166aacd099030ae467
- Status: **BYTECODE_DECOMPILED**
- Module: game_control

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- IComp7LightProgressionController — class (line 8)
  - Bases: IGameController
- IComp7LightProgressionController.onProgressPointsUpdated — assignment (line 9)
- IComp7LightProgressionController.onSettingsChanged — assignment (line 10)
- IComp7LightProgressionController.isEnabled — property (line 12)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- IComp7LightProgressionController.isFinished — property (line 16)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- IComp7LightProgressionController.progressionToken — property (line 20)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- IComp7LightProgressionController.init — method (line 24)
  - Arguments: self
- IComp7LightProgressionController.fini — method (line 27)
  - Arguments: self
- IComp7LightProgressionController.setSettings — method (line 30)
  - Arguments: self; settings
- IComp7LightProgressionController.saveCurPoints — method (line 33)
  - Arguments: self
- IComp7LightProgressionController.getPrevPoints — method (line 36)
  - Arguments: self
- IComp7LightProgressionController.getCurPoints — method (line 39)
  - Arguments: self
- IComp7LightProgressionController.getCurrentStageData — method (line 42)
  - Arguments: self
- IComp7LightProgressionController.getProgressionLevelsData — method (line 45)
  - Arguments: self
- IComp7LightProgressionController.getProgessionPointsData — method (line 48)
  - Arguments: self
- IComp7LightProgressionController.getProgressionData — method (line 51)
  - Arguments: self

## Imports and inheritance

- game_control -> __future__ (IMPORTS, line 2)
- game_control -> typing (IMPORTS, line 3)
- game_control -> skeletons.gui.game_control (IMPORTS, line 4)
- game_control -> Event (IMPORTS, line 6)
- game_control.IComp7LightProgressionController -> IGameController (INHERITS, line 8)

## Function and method calls


## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 5)

## Control flow and exception handling

- IF in game_control (line 5)
- RAISE in IComp7LightProgressionController.isEnabled (line 14)
- RAISE in IComp7LightProgressionController.isFinished (line 18)
- RAISE in IComp7LightProgressionController.progressionToken (line 22)
- RAISE in IComp7LightProgressionController.init (line 25)
- RAISE in IComp7LightProgressionController.fini (line 28)
- RAISE in IComp7LightProgressionController.setSettings (line 31)
- RAISE in IComp7LightProgressionController.saveCurPoints (line 34)
- RAISE in IComp7LightProgressionController.getPrevPoints (line 37)
- RAISE in IComp7LightProgressionController.getCurPoints (line 40)
- RAISE in IComp7LightProgressionController.getCurrentStageData (line 43)
- RAISE in IComp7LightProgressionController.getProgressionLevelsData (line 46)
- RAISE in IComp7LightProgressionController.getProgessionPointsData (line 49)
- RAISE in IComp7LightProgressionController.getProgressionData (line 52)

## Name references

- typing in game_control (line 5)
- None in IComp7LightProgressionController (line 9)
- None in IComp7LightProgressionController (line 10)
- NotImplementedError in IComp7LightProgressionController.isEnabled (line 14)
- NotImplementedError in IComp7LightProgressionController.isFinished (line 18)
- NotImplementedError in IComp7LightProgressionController.progressionToken (line 22)
- NotImplementedError in IComp7LightProgressionController.init (line 25)
- NotImplementedError in IComp7LightProgressionController.fini (line 28)
- NotImplementedError in IComp7LightProgressionController.setSettings (line 31)
- NotImplementedError in IComp7LightProgressionController.saveCurPoints (line 34)
- NotImplementedError in IComp7LightProgressionController.getPrevPoints (line 37)
- NotImplementedError in IComp7LightProgressionController.getCurPoints (line 40)
- NotImplementedError in IComp7LightProgressionController.getCurrentStageData (line 43)
- NotImplementedError in IComp7LightProgressionController.getProgressionLevelsData (line 46)
- NotImplementedError in IComp7LightProgressionController.getProgessionPointsData (line 49)
- NotImplementedError in IComp7LightProgressionController.getProgressionData (line 52)
