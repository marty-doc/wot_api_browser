# Static script analysis

- Source: scripts/client/story_mode/visual_script/voiceover_blocks.pyc
- Source type: loose
- Package: 
- SHA-1: 7aba4a032890a82397284bd9fc7ea73879b64782
- Status: **BYTECODE_DECOMPILED**
- Module: voiceover_blocks

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- PlayVoiceover — class (line 7)
  - Bases: Block; SoundMeta
- PlayVoiceover.__init__ — method (line 9)
  - Arguments: self
- PlayVoiceover.validate — method (line 18)
  - Arguments: self
- PlayVoiceover._execute — method (line 23)
  - Arguments: self
- PlayVoiceover._execute.manager — assignment (line 27)
- PlayVoiceover._execute.ctx — assignment (line 28)
- PlayVoiceover._execute.delay — assignment (line 32)
- PlayVoiceover._execute.delay — assignment (line 34)
- StopVoiceover — class (line 40)
  - Bases: Block; SoundMeta
- StopVoiceover.__init__ — method (line 42)
  - Arguments: self
- StopVoiceover._execute — method (line 47)
  - Arguments: self
- StopVoiceover._execute.manager — assignment (line 50)

## Imports and inheritance

- voiceover_blocks -> __future__ (IMPORTS, line 2)
- voiceover_blocks -> visual_script.block (IMPORTS, line 3)
- voiceover_blocks -> visual_script.slot_types (IMPORTS, line 4)
- voiceover_blocks -> visual_script_client.sound_blocks (IMPORTS, line 5)
- voiceover_blocks.PlayVoiceover -> Block (INHERITS, line 7)
- voiceover_blocks.PlayVoiceover -> SoundMeta (INHERITS, line 7)
- voiceover_blocks -> helpers (IMPORTS, line 25)
- voiceover_blocks -> story_mode.skeletons.voiceover_controller (IMPORTS, line 26)
- voiceover_blocks.StopVoiceover -> Block (INHERITS, line 40)
- voiceover_blocks.StopVoiceover -> SoundMeta (INHERITS, line 40)
- voiceover_blocks -> helpers (IMPORTS, line 48)
- voiceover_blocks -> story_mode.skeletons.voiceover_controller (IMPORTS, line 49)

## Function and method calls

- PlayVoiceover.__init__ -> super().__init__ (line 10)
- PlayVoiceover.__init__ -> super (line 10)
- PlayVoiceover.__init__ -> self._makeEventInputSlot (line 11)
- PlayVoiceover.__init__ -> self._makeDataInputSlot (line 12)
- PlayVoiceover.__init__ -> self._makeDataInputSlot (line 13)
- PlayVoiceover.__init__ -> self._makeDataInputSlot (line 14)
- PlayVoiceover.__init__ -> self._makeEventOutputSlot (line 15)
- PlayVoiceover.__init__ -> self._makeEventOutputSlot (line 16)
- PlayVoiceover.validate -> self._voiceover.hasValue (line 19)
- PlayVoiceover.validate -> super().validate (line 21)
- PlayVoiceover.validate -> super (line 21)
- PlayVoiceover._execute -> self._voiceover.hasValue (line 24)
- PlayVoiceover._execute -> dependency.instance (line 27)
- PlayVoiceover._execute -> self._vehicle.hasValue (line 29)
- PlayVoiceover._execute -> self._vehicle.getValue (line 30)
- PlayVoiceover._execute -> self._delay.hasValue (line 31)
- PlayVoiceover._execute -> self._delay.getValue (line 31)
- PlayVoiceover._execute -> self._delay.getValue (line 34)
- PlayVoiceover._execute -> manager.playVoiceover (line 35)
- PlayVoiceover._execute -> self._voiceover.getValue (line 35)
- PlayVoiceover._execute -> self._out.call (line 36)
- StopVoiceover.__init__ -> super().__init__ (line 43)
- StopVoiceover.__init__ -> super (line 43)
- StopVoiceover.__init__ -> self._makeEventInputSlot (line 44)
- StopVoiceover.__init__ -> self._makeEventOutputSlot (line 45)
- StopVoiceover._execute -> dependency.instance (line 50)
- StopVoiceover._execute -> manager.stopVoiceover (line 51)
- StopVoiceover._execute -> self._out.call (line 52)

## Attribute access

- super().__init__ [LOAD] (line 10)
- self._in [STORE] (line 11)
- self._makeEventInputSlot [LOAD] (line 11)
- self._execute [LOAD] (line 11)
- self._vehicle [STORE] (line 12)
- self._makeDataInputSlot [LOAD] (line 12)
- SLOT_TYPE.VEHICLE [LOAD] (line 12)
- self._voiceover [STORE] (line 13)
- self._makeDataInputSlot [LOAD] (line 13)
- SLOT_TYPE.STR [LOAD] (line 13)
- self._delay [STORE] (line 14)
- self._makeDataInputSlot [LOAD] (line 14)
- SLOT_TYPE.FLOAT [LOAD] (line 14)
- self._out [STORE] (line 15)
- self._makeEventOutputSlot [LOAD] (line 15)
- self._finished [STORE] (line 16)
- self._makeEventOutputSlot [LOAD] (line 16)
- self._voiceover.hasValue [LOAD] (line 19)
- self._voiceover [LOAD] (line 19)
- super().validate [LOAD] (line 21)
- self._voiceover.hasValue [LOAD] (line 24)
- self._voiceover [LOAD] (line 24)
- dependency.instance [LOAD] (line 27)
- self._finished.call [LOAD] (line 28)
- self._finished [LOAD] (line 28)
- self._vehicle.hasValue [LOAD] (line 29)
- self._vehicle [LOAD] (line 29)
- self._vehicle.getValue().id [LOAD] (line 30)
- self._vehicle.getValue [LOAD] (line 30)
- self._vehicle [LOAD] (line 30)
- self._delay.hasValue [LOAD] (line 31)
- self._delay [LOAD] (line 31)
- self._delay.getValue [LOAD] (line 31)
- self._delay [LOAD] (line 31)
- self._delay.getValue [LOAD] (line 34)
- self._delay [LOAD] (line 34)
- manager.playVoiceover [LOAD] (line 35)
- self._voiceover.getValue [LOAD] (line 35)
- self._voiceover [LOAD] (line 35)
- self._out.call [LOAD] (line 36)
- self._out [LOAD] (line 36)
- super().__init__ [LOAD] (line 43)
- self._in [STORE] (line 44)
- self._makeEventInputSlot [LOAD] (line 44)
- self._execute [LOAD] (line 44)
- self._out [STORE] (line 45)
- self._makeEventOutputSlot [LOAD] (line 45)
- dependency.instance [LOAD] (line 50)
- manager.stopVoiceover [LOAD] (line 51)
- self._out.call [LOAD] (line 52)
- self._out [LOAD] (line 52)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in PlayVoiceover.__init__ (line 11)
- ATTRIBUTE_ASSIGNMENT in PlayVoiceover.__init__ (line 12)
- ATTRIBUTE_ASSIGNMENT in PlayVoiceover.__init__ (line 13)
- ATTRIBUTE_ASSIGNMENT in PlayVoiceover.__init__ (line 14)
- ATTRIBUTE_ASSIGNMENT in PlayVoiceover.__init__ (line 15)
- ATTRIBUTE_ASSIGNMENT in PlayVoiceover.__init__ (line 16)
- IF in PlayVoiceover.validate (line 19)
- RETURN in PlayVoiceover.validate (line 20)
- RETURN in PlayVoiceover.validate (line 21)
- IF in PlayVoiceover._execute (line 24)
- IF in PlayVoiceover._execute (line 29)
- IF in PlayVoiceover._execute (line 31)
- RETURN in PlayVoiceover._execute (line 37)
- ATTRIBUTE_ASSIGNMENT in StopVoiceover.__init__ (line 44)
- ATTRIBUTE_ASSIGNMENT in StopVoiceover.__init__ (line 45)

## Name references

- super in PlayVoiceover.__init__ (line 10)
- PlayVoiceover in PlayVoiceover.__init__ (line 10)
- self in PlayVoiceover.__init__ (line 10)
- args in PlayVoiceover.__init__ (line 10)
- kwargs in PlayVoiceover.__init__ (line 10)
- self in PlayVoiceover.__init__ (line 11)
- self in PlayVoiceover.__init__ (line 11)
- self in PlayVoiceover.__init__ (line 11)
- self in PlayVoiceover.__init__ (line 12)
- self in PlayVoiceover.__init__ (line 12)
- SLOT_TYPE in PlayVoiceover.__init__ (line 12)
- self in PlayVoiceover.__init__ (line 13)
- self in PlayVoiceover.__init__ (line 13)
- SLOT_TYPE in PlayVoiceover.__init__ (line 13)
- self in PlayVoiceover.__init__ (line 14)
- self in PlayVoiceover.__init__ (line 14)
- SLOT_TYPE in PlayVoiceover.__init__ (line 14)
- self in PlayVoiceover.__init__ (line 15)
- self in PlayVoiceover.__init__ (line 15)
- self in PlayVoiceover.__init__ (line 16)
- self in PlayVoiceover.__init__ (line 16)
- self in PlayVoiceover.validate (line 19)
- super in PlayVoiceover.validate (line 21)
- PlayVoiceover in PlayVoiceover.validate (line 21)
- self in PlayVoiceover.validate (line 21)
- self in PlayVoiceover._execute (line 24)
- dependency in PlayVoiceover._execute (line 27)
- IVoiceoverManager in PlayVoiceover._execute (line 27)
- self in PlayVoiceover._execute (line 28)
- self in PlayVoiceover._execute (line 29)
- ctx in PlayVoiceover._execute (line 30)
- self in PlayVoiceover._execute (line 30)
- self in PlayVoiceover._execute (line 31)
- self in PlayVoiceover._execute (line 31)
- None in PlayVoiceover._execute (line 32)
- self in PlayVoiceover._execute (line 34)
- manager in PlayVoiceover._execute (line 35)
- self in PlayVoiceover._execute (line 35)
- ctx in PlayVoiceover._execute (line 35)
- delay in PlayVoiceover._execute (line 35)
- self in PlayVoiceover._execute (line 36)
- super in StopVoiceover.__init__ (line 43)
- StopVoiceover in StopVoiceover.__init__ (line 43)
- self in StopVoiceover.__init__ (line 43)
- args in StopVoiceover.__init__ (line 43)
- kwargs in StopVoiceover.__init__ (line 43)
- self in StopVoiceover.__init__ (line 44)
- self in StopVoiceover.__init__ (line 44)
- self in StopVoiceover.__init__ (line 44)
- self in StopVoiceover.__init__ (line 45)
- self in StopVoiceover.__init__ (line 45)
- dependency in StopVoiceover._execute (line 50)
- IVoiceoverManager in StopVoiceover._execute (line 50)
- manager in StopVoiceover._execute (line 51)
- self in StopVoiceover._execute (line 52)
