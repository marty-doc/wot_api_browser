# Static script analysis

- Source: scripts/client/gui/marathon/example_marathon.pyc
- Source type: loose
- Package: 
- SHA-1: 9d8551d19e20dcd1d8932493a8ca31d551684929
- Status: **BYTECODE_DECOMPILED**
- Module: example_marathon

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ExampleMarathonEvent — class (line 8)
  - Bases: MarathonEvent
- ExampleMarathonEvent.label — property (line 10)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ExampleMarathonEvent.tabTooltip — property (line 14)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ExampleMarathonEvent.entryTooltip — property (line 18)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ExampleMarathonEvent.tokenPrefix — property (line 22)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ExampleMarathonEvent.grindPostfix — property (line 26)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ExampleMarathonEvent.proPostfix — property (line 30)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ExampleMarathonEvent.finishedPostfix — property (line 34)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ExampleMarathonEvent.packagePrefix — property (line 38)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ExampleMarathonEvent.packageTemplate — property (line 42)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ExampleMarathonEvent.isNeedHandlingEscape — property (line 46)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ExampleMarathonEvent.createMarathonWebHandlers — method (line 50)
  - Arguments: self
- ExampleMarathon — class (line 55)
  - Bases: MarathonEventContainer
  - Decorators: Call(func=Name(id='marathonCreator', ctx=Load()), args=[Name(id='ExampleMarathonEvent', ctx=Load())], keywords=[], starargs=None, kwargs=None)
- ExampleMarathon._override — method (line 59)
  - Arguments: self

## Imports and inheritance

- example_marathon -> gui.impl.gen (IMPORTS, line 2)
- example_marathon -> gui.marathon.marathon_event (IMPORTS, line 3)
- example_marathon -> gui.marathon.marathon_event_container (IMPORTS, line 4)
- example_marathon -> gui.marathon.marathon_event_controller (IMPORTS, line 5)
- example_marathon -> gui.Scaleform.locale.QUESTS (IMPORTS, line 6)
- example_marathon.ExampleMarathonEvent -> MarathonEvent (INHERITS, line 8)
- example_marathon -> gui.marathon.web_handlers (IMPORTS, line 51)
- example_marathon.ExampleMarathon -> MarathonEventContainer (INHERITS, line 55)

## Function and method calls

- ExampleMarathonEvent.label -> R.strings.quests.missions.tab.label.may21_marathon (line 12)
- ExampleMarathonEvent.createMarathonWebHandlers -> createDefaultMarathonWebHandlers (line 52)

## Attribute access

- R.strings.quests.missions.tab.label.may21_marathon [LOAD] (line 12)
- R.strings.quests.missions.tab.label [LOAD] (line 12)
- R.strings.quests.missions.tab [LOAD] (line 12)
- R.strings.quests.missions [LOAD] (line 12)
- R.strings.quests [LOAD] (line 12)
- R.strings [LOAD] (line 12)
- QUESTS.MISSIONS_TAB_MAY21_MARATHON [LOAD] (line 16)
- self._data.tooltips [LOAD] (line 20)
- self._data [LOAD] (line 20)
- self._data.tokenPrefix [LOAD] (line 24)
- self._data [LOAD] (line 24)
- self._data.grindPostfix [LOAD] (line 28)
- self._data [LOAD] (line 28)
- self._data.proPostfix [LOAD] (line 32)
- self._data [LOAD] (line 32)
- self._data.finishedPostfix [LOAD] (line 36)
- self._data [LOAD] (line 36)
- self._data.packagePrefix [LOAD] (line 40)
- self._data [LOAD] (line 40)
- self._data.packageTemplate [LOAD] (line 44)
- self._data [LOAD] (line 44)
- self.prefix [STORE] (line 60)
- self.tokenPrefix [STORE] (line 61)
- self.packagePrefix [STORE] (line 62)
- self.packageTemplate [STORE] (line 63)
- self.hangarFlagName [STORE] (line 64)
- self.grindPostfix [STORE] (line 65)
- self.proPostfix [STORE] (line 66)
- self.finishedPostfix [STORE] (line 67)
- self.questsInChain [STORE] (line 68)
- self.minVehicleLevel [STORE] (line 69)
- self.questsPerStep [STORE] (line 70)

## Control flow and exception handling

- RETURN in ExampleMarathonEvent.label (line 12)
- RETURN in ExampleMarathonEvent.tabTooltip (line 16)
- RETURN in ExampleMarathonEvent.entryTooltip (line 20)
- RETURN in ExampleMarathonEvent.tokenPrefix (line 24)
- RETURN in ExampleMarathonEvent.grindPostfix (line 28)
- RETURN in ExampleMarathonEvent.proPostfix (line 32)
- RETURN in ExampleMarathonEvent.finishedPostfix (line 36)
- RETURN in ExampleMarathonEvent.packagePrefix (line 40)
- RETURN in ExampleMarathonEvent.packageTemplate (line 44)
- RETURN in ExampleMarathonEvent.isNeedHandlingEscape (line 48)
- RETURN in ExampleMarathonEvent.createMarathonWebHandlers (line 52)
- ATTRIBUTE_ASSIGNMENT in ExampleMarathon._override (line 60)
- ATTRIBUTE_ASSIGNMENT in ExampleMarathon._override (line 61)
- ATTRIBUTE_ASSIGNMENT in ExampleMarathon._override (line 62)
- ATTRIBUTE_ASSIGNMENT in ExampleMarathon._override (line 63)
- ATTRIBUTE_ASSIGNMENT in ExampleMarathon._override (line 64)
- ATTRIBUTE_ASSIGNMENT in ExampleMarathon._override (line 65)
- ATTRIBUTE_ASSIGNMENT in ExampleMarathon._override (line 66)
- ATTRIBUTE_ASSIGNMENT in ExampleMarathon._override (line 67)
- ATTRIBUTE_ASSIGNMENT in ExampleMarathon._override (line 68)
- ATTRIBUTE_ASSIGNMENT in ExampleMarathon._override (line 69)
- ATTRIBUTE_ASSIGNMENT in ExampleMarathon._override (line 70)

## Name references

- R in ExampleMarathonEvent.label (line 12)
- QUESTS in ExampleMarathonEvent.tabTooltip (line 16)
- self in ExampleMarathonEvent.entryTooltip (line 20)
- self in ExampleMarathonEvent.tokenPrefix (line 24)
- self in ExampleMarathonEvent.grindPostfix (line 28)
- self in ExampleMarathonEvent.proPostfix (line 32)
- self in ExampleMarathonEvent.finishedPostfix (line 36)
- self in ExampleMarathonEvent.packagePrefix (line 40)
- self in ExampleMarathonEvent.packageTemplate (line 44)
- True in ExampleMarathonEvent.isNeedHandlingEscape (line 48)
- createDefaultMarathonWebHandlers in ExampleMarathonEvent.createMarathonWebHandlers (line 52)
- self in ExampleMarathon._override (line 60)
- self in ExampleMarathon._override (line 61)
- self in ExampleMarathon._override (line 62)
- self in ExampleMarathon._override (line 63)
- self in ExampleMarathon._override (line 64)
- self in ExampleMarathon._override (line 65)
- self in ExampleMarathon._override (line 66)
- self in ExampleMarathon._override (line 67)
- self in ExampleMarathon._override (line 68)
- self in ExampleMarathon._override (line 69)
- self in ExampleMarathon._override (line 70)
