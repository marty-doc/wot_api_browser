# Static script analysis

- Source: scripts/client/holiday_ops/gui/impl/lobby/reward/reward_video_handler.pyc
- Source type: loose
- Package: 
- SHA-1: f0710b06ca2c7230135c27385cc387f3149beafc
- Status: **BYTECODE_DECOMPILED**
- Module: reward_video_handler

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _PetRewardVideoStates — class (line 6)
  - Bases: CONST_CONTAINER
- _PetRewardVideoStates.GROUP — assignment (line 7)
- _PetRewardVideoStates.START — assignment (line 8)
- _PetRewardVideoStates.DONE — assignment (line 9)
- _PetRewardVideoEvents — class (line 12)
  - Bases: CONST_CONTAINER
- _PetRewardVideoEvents.VIDEO_DAY_START — assignment (line 13)
- _PetRewardVideoEvents.VIDEO_NIGHT_START — assignment (line 14)
- _PetRewardVideoEvents.VIDEO_DONE — assignment (line 15)
- _PetRewardVideoEvents.VIDEO_PAUSE — assignment (line 16)
- _PetRewardVideoEvents.VIDEO_RESUME — assignment (line 17)
- PetRewardVideoStartStopHandler — class (line 20)
  - Bases: VideoStartStopHandler
- PetRewardVideoStartStopHandler._videoStates — assignment (line 21)
- PetRewardVideoStartStopHandler._videoSoundEvents — assignment (line 22)
- PetRewardVideoStartStopHandler.onVideoStart — method (line 24)
  - Arguments: self; isDayHangar
  - Defaults: Name(id='True', ctx=Load())

## Imports and inheritance

- reward_video_handler -> __future__ (IMPORTS, line 2)
- reward_video_handler -> holiday_ops.gui.impl.lobby.helpers.sounds.video_handler (IMPORTS, line 3)
- reward_video_handler -> shared_utils (IMPORTS, line 4)
- reward_video_handler._PetRewardVideoStates -> CONST_CONTAINER (INHERITS, line 6)
- reward_video_handler._PetRewardVideoEvents -> CONST_CONTAINER (INHERITS, line 12)
- reward_video_handler.PetRewardVideoStartStopHandler -> VideoStartStopHandler (INHERITS, line 20)

## Function and method calls

- PetRewardVideoStartStopHandler.onVideoStart -> self.onVideoStartEvent (line 25)

## Attribute access

- self.onVideoStartEvent [LOAD] (line 25)
- self._videoSoundEvents.VIDEO_DAY_START [LOAD] (line 25)
- self._videoSoundEvents [LOAD] (line 25)
- self._videoSoundEvents.VIDEO_NIGHT_START [LOAD] (line 25)
- self._videoSoundEvents [LOAD] (line 25)

## Control flow and exception handling


## Name references

- _PetRewardVideoStates in PetRewardVideoStartStopHandler (line 21)
- _PetRewardVideoEvents in PetRewardVideoStartStopHandler (line 22)
- self in PetRewardVideoStartStopHandler.onVideoStart (line 25)
- isDayHangar in PetRewardVideoStartStopHandler.onVideoStart (line 25)
- self in PetRewardVideoStartStopHandler.onVideoStart (line 25)
- self in PetRewardVideoStartStopHandler.onVideoStart (line 25)
