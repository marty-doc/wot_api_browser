# Static script analysis

- Source: scripts/client/grinch_progression/gui/server_events/event_items.pyc
- Source type: loose
- Package: 
- SHA-1: 1744f68a87f7c03a4326c250dce8ff9b79eaeb42
- Status: **BYTECODE_DECOMPILED**
- Module: event_items

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- GrinchToken — class (line 14)
  - Bases: Token
- GrinchToken.__init__ — method (line 16)
  - Arguments: self; path; data
- GrinchToken.__init__.styleID — assignment (line 18)
- GrinchAccountRequirements — class (line 24)
  - Bases: AccountRequirements
- GrinchAccountRequirements._handleCondition — method (line 26)
  - Arguments: self; name; data; uniqueName; group
- GrinchQuest — class (line 32)
  - Bases: Quest
- GrinchQuest.__init__ — method (line 34)
  - Arguments: self; qID; data; progress
  - Defaults: Name(id='None', ctx=Load())
- GrinchQuestBuilder — class (line 39)
  - Bases: IQuestBuilder
- GrinchQuestBuilder.isSuitableQuest — classmethod (line 41)
  - Arguments: cls; questType; qID
  - Decorators: Name(id='classmethod', ctx=Load())
- GrinchQuestBuilder.buildQuest — classmethod (line 45)
  - Arguments: cls; questType; qID; data; progress; expiryTime
  - Defaults: Name(id='None', ctx=Load()); Name(id='None', ctx=Load())
  - Decorators: Name(id='classmethod', ctx=Load())
- registerGrinchQuestBuilder — function (line 50)

## Imports and inheritance

- event_items -> __future__ (IMPORTS, line 2)
- event_items -> typing (IMPORTS, line 3)
- event_items -> constants (IMPORTS, line 4)
- event_items -> gui.server_events.conditions (IMPORTS, line 5)
- event_items -> gui.server_events.event_items (IMPORTS, line 6)
- event_items -> gui.server_events.formatters (IMPORTS, line 7)
- event_items -> gui.server_events.parsers (IMPORTS, line 8)
- event_items -> grinch_progression.gui.utils (IMPORTS, line 9)
- event_items -> typing (IMPORTS, line 11)
- event_items -> gui.server_events.conditions (IMPORTS, line 12)
- event_items.GrinchToken -> Token (INHERITS, line 14)
- event_items.GrinchAccountRequirements -> AccountRequirements (INHERITS, line 24)
- event_items.GrinchQuest -> Quest (INHERITS, line 32)
- event_items.GrinchQuestBuilder -> IQuestBuilder (INHERITS, line 39)
- event_items -> gui.shared.system_factory (IMPORTS, line 51)

## Function and method calls

- GrinchToken.__init__ -> super().__init__ (line 17)
- GrinchToken.__init__ -> super (line 17)
- GrinchToken.__init__ -> GRINCH_TOKEN_STYLE_BY_ID.get (line 18)
- GrinchToken.__init__ -> TokenComplex (line 20)
- GrinchAccountRequirements._handleCondition -> GrinchToken (line 28)
- GrinchAccountRequirements._handleCondition -> super()._handleCondition (line 29)
- GrinchAccountRequirements._handleCondition -> super (line 29)
- GrinchQuest.__init__ -> super().__init__ (line 35)
- GrinchQuest.__init__ -> super (line 35)
- GrinchQuest.__init__ -> GrinchAccountRequirements (line 36)
- GrinchQuest.__init__ -> self.accountReqs.getSection (line 36)
- GrinchQuestBuilder.isSuitableQuest -> qID.startswith (line 43)
- GrinchQuestBuilder.buildQuest -> GrinchQuest (line 47)
- registerGrinchQuestBuilder -> registerQuestBuilder (line 52)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 10)
- super().__init__ [LOAD] (line 17)
- GRINCH_TOKEN_STYLE_BY_ID.get [LOAD] (line 18)
- self._id [LOAD] (line 18)
- self._complex [STORE] (line 20)
- self._id [LOAD] (line 20)
- super()._handleCondition [LOAD] (line 29)
- super().__init__ [LOAD] (line 35)
- self.accountReqs [STORE] (line 36)
- self.accountReqs.getSection [LOAD] (line 36)
- self.accountReqs [LOAD] (line 36)
- EVENT_TYPE.BATTLE_QUEST [LOAD] (line 43)
- qID.startswith [LOAD] (line 43)

## Control flow and exception handling

- IF in event_items (line 10)
- IF in GrinchToken.__init__ (line 19)
- ATTRIBUTE_ASSIGNMENT in GrinchToken.__init__ (line 20)
- RETURN in GrinchToken.__init__ (line 21)
- IF in GrinchAccountRequirements._handleCondition (line 27)
- RETURN in GrinchAccountRequirements._handleCondition (line 28)
- RETURN in GrinchAccountRequirements._handleCondition (line 29)
- ATTRIBUTE_ASSIGNMENT in GrinchQuest.__init__ (line 36)
- RETURN in GrinchQuestBuilder.isSuitableQuest (line 43)
- RETURN in GrinchQuestBuilder.buildQuest (line 47)

## Name references

- typing in event_items (line 10)
- super in GrinchToken.__init__ (line 17)
- GrinchToken in GrinchToken.__init__ (line 17)
- self in GrinchToken.__init__ (line 17)
- path in GrinchToken.__init__ (line 17)
- data in GrinchToken.__init__ (line 17)
- GRINCH_TOKEN_STYLE_BY_ID in GrinchToken.__init__ (line 18)
- self in GrinchToken.__init__ (line 18)
- styleID in GrinchToken.__init__ (line 19)
- None in GrinchToken.__init__ (line 19)
- self in GrinchToken.__init__ (line 20)
- TokenComplex in GrinchToken.__init__ (line 20)
- True in GrinchToken.__init__ (line 20)
- styleID in GrinchToken.__init__ (line 20)
- self in GrinchToken.__init__ (line 20)
- name in GrinchAccountRequirements._handleCondition (line 27)
- GrinchToken in GrinchAccountRequirements._handleCondition (line 28)
- uniqueName in GrinchAccountRequirements._handleCondition (line 28)
- data in GrinchAccountRequirements._handleCondition (line 28)
- super in GrinchAccountRequirements._handleCondition (line 29)
- GrinchAccountRequirements in GrinchAccountRequirements._handleCondition (line 29)
- self in GrinchAccountRequirements._handleCondition (line 29)
- name in GrinchAccountRequirements._handleCondition (line 29)
- data in GrinchAccountRequirements._handleCondition (line 29)
- uniqueName in GrinchAccountRequirements._handleCondition (line 29)
- group in GrinchAccountRequirements._handleCondition (line 29)
- super in GrinchQuest.__init__ (line 35)
- GrinchQuest in GrinchQuest.__init__ (line 35)
- self in GrinchQuest.__init__ (line 35)
- qID in GrinchQuest.__init__ (line 35)
- data in GrinchQuest.__init__ (line 35)
- progress in GrinchQuest.__init__ (line 35)
- self in GrinchQuest.__init__ (line 36)
- GrinchAccountRequirements in GrinchQuest.__init__ (line 36)
- self in GrinchQuest.__init__ (line 36)
- questType in GrinchQuestBuilder.isSuitableQuest (line 43)
- EVENT_TYPE in GrinchQuestBuilder.isSuitableQuest (line 43)
- qID in GrinchQuestBuilder.isSuitableQuest (line 43)
- GRINCH_PROGRESSION_QUEST_PREFIX in GrinchQuestBuilder.isSuitableQuest (line 43)
- GrinchQuest in GrinchQuestBuilder.buildQuest (line 47)
- qID in GrinchQuestBuilder.buildQuest (line 47)
- data in GrinchQuestBuilder.buildQuest (line 47)
- progress in GrinchQuestBuilder.buildQuest (line 47)
- registerQuestBuilder in registerGrinchQuestBuilder (line 52)
- GrinchQuestBuilder in registerGrinchQuestBuilder (line 52)
