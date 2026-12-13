# Static script analysis

- Source: scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/video_handler.pyc
- Source type: loose
- Package: 
- SHA-1: 62ef6c6ea33ba6632e4f9419d0e80174209de8c6
- Status: **BYTECODE_DECOMPILED**
- Module: video_handler

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- VideoStartStopHandler — class (line 6)
  - Bases: object
- VideoStartStopHandler._videoStates — assignment (line 7)
- VideoStartStopHandler._videoSoundEvents — assignment (line 8)
- VideoStartStopHandler.__slots__ — assignment (line 9)
- VideoStartStopHandler.__init__ — method (line 11)
  - Arguments: self; checkPauseOnStart
  - Defaults: Name(id='True', ctx=Load())
- VideoStartStopHandler.setIsNeedPause — method (line 15)
  - Arguments: self; isNeedPause
- VideoStartStopHandler.onVideoStartEvent — method (line 25)
  - Arguments: self; eventName
- VideoStartStopHandler.onVideoDone — method (line 32)
  - Arguments: self

## Imports and inheritance

- video_handler -> __future__ (IMPORTS, line 2)
- video_handler -> WWISE (IMPORTS, line 3)
- video_handler -> Windowing (IMPORTS, line 4)
- video_handler.VideoStartStopHandler -> object (INHERITS, line 6)

## Function and method calls

- VideoStartStopHandler.setIsNeedPause -> WWISE.WW_eventGlobal (line 19)
- VideoStartStopHandler.setIsNeedPause -> WWISE.WW_setState (line 20)
- VideoStartStopHandler.setIsNeedPause -> WWISE.WW_eventGlobal (line 22)
- VideoStartStopHandler.setIsNeedPause -> WWISE.WW_setState (line 23)
- VideoStartStopHandler.onVideoStartEvent -> WWISE.WW_eventGlobal (line 26)
- VideoStartStopHandler.onVideoStartEvent -> WWISE.WW_setState (line 27)
- VideoStartStopHandler.onVideoStartEvent -> Windowing.isWindowAccessible (line 29)
- VideoStartStopHandler.onVideoStartEvent -> WWISE.WW_eventGlobal (line 30)
- VideoStartStopHandler.onVideoDone -> WWISE.WW_eventGlobal (line 34)
- VideoStartStopHandler.onVideoDone -> WWISE.WW_setState (line 35)

## Attribute access

- self.__checkPauseOnStart [STORE] (line 12)
- self.__started [STORE] (line 13)
- self.__started [LOAD] (line 16)
- WWISE.WW_eventGlobal [LOAD] (line 19)
- self._videoSoundEvents.VIDEO_PAUSE [LOAD] (line 19)
- self._videoSoundEvents [LOAD] (line 19)
- WWISE.WW_setState [LOAD] (line 20)
- self._videoStates.GROUP [LOAD] (line 20)
- self._videoStates [LOAD] (line 20)
- self._videoStates.DONE [LOAD] (line 20)
- self._videoStates [LOAD] (line 20)
- WWISE.WW_eventGlobal [LOAD] (line 22)
- self._videoSoundEvents.VIDEO_RESUME [LOAD] (line 22)
- self._videoSoundEvents [LOAD] (line 22)
- WWISE.WW_setState [LOAD] (line 23)
- self._videoStates.GROUP [LOAD] (line 23)
- self._videoStates [LOAD] (line 23)
- self._videoStates.START [LOAD] (line 23)
- self._videoStates [LOAD] (line 23)
- WWISE.WW_eventGlobal [LOAD] (line 26)
- WWISE.WW_setState [LOAD] (line 27)
- self._videoStates.GROUP [LOAD] (line 27)
- self._videoStates [LOAD] (line 27)
- self._videoStates.START [LOAD] (line 27)
- self._videoStates [LOAD] (line 27)
- self.__started [STORE] (line 28)
- self.__checkPauseOnStart [LOAD] (line 29)
- Windowing.isWindowAccessible [LOAD] (line 29)
- WWISE.WW_eventGlobal [LOAD] (line 30)
- self._videoSoundEvents.VIDEO_PAUSE [LOAD] (line 30)
- self._videoSoundEvents [LOAD] (line 30)
- self.__started [LOAD] (line 33)
- WWISE.WW_eventGlobal [LOAD] (line 34)
- self._videoSoundEvents.VIDEO_DONE [LOAD] (line 34)
- self._videoSoundEvents [LOAD] (line 34)
- WWISE.WW_setState [LOAD] (line 35)
- self._videoStates.GROUP [LOAD] (line 35)
- self._videoStates [LOAD] (line 35)
- self._videoStates.DONE [LOAD] (line 35)
- self._videoStates [LOAD] (line 35)
- self.__started [STORE] (line 36)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in VideoStartStopHandler.__init__ (line 12)
- ATTRIBUTE_ASSIGNMENT in VideoStartStopHandler.__init__ (line 13)
- IF in VideoStartStopHandler.setIsNeedPause (line 16)
- RETURN in VideoStartStopHandler.setIsNeedPause (line 17)
- IF in VideoStartStopHandler.setIsNeedPause (line 18)
- ATTRIBUTE_ASSIGNMENT in VideoStartStopHandler.onVideoStartEvent (line 28)
- IF in VideoStartStopHandler.onVideoStartEvent (line 29)
- IF in VideoStartStopHandler.onVideoDone (line 33)
- ATTRIBUTE_ASSIGNMENT in VideoStartStopHandler.onVideoDone (line 36)

## Name references

- None in VideoStartStopHandler (line 7)
- None in VideoStartStopHandler (line 8)
- self in VideoStartStopHandler.__init__ (line 12)
- checkPauseOnStart in VideoStartStopHandler.__init__ (line 12)
- self in VideoStartStopHandler.__init__ (line 13)
- False in VideoStartStopHandler.__init__ (line 13)
- self in VideoStartStopHandler.setIsNeedPause (line 16)
- isNeedPause in VideoStartStopHandler.setIsNeedPause (line 18)
- WWISE in VideoStartStopHandler.setIsNeedPause (line 19)
- self in VideoStartStopHandler.setIsNeedPause (line 19)
- WWISE in VideoStartStopHandler.setIsNeedPause (line 20)
- self in VideoStartStopHandler.setIsNeedPause (line 20)
- self in VideoStartStopHandler.setIsNeedPause (line 20)
- WWISE in VideoStartStopHandler.setIsNeedPause (line 22)
- self in VideoStartStopHandler.setIsNeedPause (line 22)
- WWISE in VideoStartStopHandler.setIsNeedPause (line 23)
- self in VideoStartStopHandler.setIsNeedPause (line 23)
- self in VideoStartStopHandler.setIsNeedPause (line 23)
- WWISE in VideoStartStopHandler.onVideoStartEvent (line 26)
- eventName in VideoStartStopHandler.onVideoStartEvent (line 26)
- WWISE in VideoStartStopHandler.onVideoStartEvent (line 27)
- self in VideoStartStopHandler.onVideoStartEvent (line 27)
- self in VideoStartStopHandler.onVideoStartEvent (line 27)
- self in VideoStartStopHandler.onVideoStartEvent (line 28)
- True in VideoStartStopHandler.onVideoStartEvent (line 28)
- self in VideoStartStopHandler.onVideoStartEvent (line 29)
- Windowing in VideoStartStopHandler.onVideoStartEvent (line 29)
- WWISE in VideoStartStopHandler.onVideoStartEvent (line 30)
- self in VideoStartStopHandler.onVideoStartEvent (line 30)
- self in VideoStartStopHandler.onVideoDone (line 33)
- WWISE in VideoStartStopHandler.onVideoDone (line 34)
- self in VideoStartStopHandler.onVideoDone (line 34)
- WWISE in VideoStartStopHandler.onVideoDone (line 35)
- self in VideoStartStopHandler.onVideoDone (line 35)
- self in VideoStartStopHandler.onVideoDone (line 35)
- self in VideoStartStopHandler.onVideoDone (line 36)
- False in VideoStartStopHandler.onVideoDone (line 36)
