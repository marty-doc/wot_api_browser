# Static script analysis

- Source: scripts/client/messenger/proto/bw/find_criteria.pyc
- Source type: loose
- Package: 
- SHA-1: cd4023435a54192bd3696ccd7d7dd918c52b02fe
- Status: **BYTECODE_DECOMPILED**
- Module: find_criteria

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BWAllChannelFindCriteria — class (line 8)
  - Bases: IEntityFindCriteria
- BWAllChannelFindCriteria.filter — method (line 10)
  - Arguments: self; entity
- BWPrbChannelFindCriteria — class (line 14)
  - Bases: IEntityFindCriteria
- BWPrbChannelFindCriteria.__init__ — method (line 16)
  - Arguments: self; prbType
- BWPrbChannelFindCriteria.filter — method (line 20)
  - Arguments: self; entity
- BWLazyChannelFindCriteria — class (line 24)
  - Bases: IEntityFindCriteria
- BWLazyChannelFindCriteria.__init__ — method (line 26)
  - Arguments: self; criteria
- BWLazyChannelFindCriteria.filter — method (line 34)
  - Arguments: self; entity
- BWActiveChannelFindCriteria — class (line 38)
  - Bases: IEntityFindCriteria
- BWActiveChannelFindCriteria.filter — method (line 40)
  - Arguments: self; entity
- BWActiveChannelFindCriteria.filter.data — assignment (line 43)
- BWActiveChannelFindCriteria.filter.flags — assignment (line 44)
- BWClanChannelFindCriteria — class (line 48)
  - Bases: IEntityFindCriteria
- BWClanChannelFindCriteria.filter — method (line 50)
  - Arguments: self; entity
- BWLobbyChannelFindCriteria — class (line 54)
  - Bases: IEntityFindCriteria
- BWLobbyChannelFindCriteria.filter — method (line 56)
  - Arguments: self; entity
- BWBattleChannelFindCriteria — class (line 60)
  - Bases: IEntityFindCriteria
- BWBattleChannelFindCriteria.filter — method (line 62)
  - Arguments: self; entity
- BWBattleTeamChannelFindCriteria — class (line 66)
  - Bases: IEntityFindCriteria
- BWBattleTeamChannelFindCriteria.filter — method (line 68)
  - Arguments: self; entity
- BWBattleTeamChannelFindCriteria.filter.result — assignment (line 69)
- BWBattleTeamChannelFindCriteria.filter.flags — assignment (line 71)

## Imports and inheritance

- find_criteria -> __future__ (IMPORTS, line 2)
- find_criteria -> chat_shared (IMPORTS, line 3)
- find_criteria -> messenger.m_constants (IMPORTS, line 4)
- find_criteria -> messenger.proto.bw.entities (IMPORTS, line 5)
- find_criteria -> messenger.proto.interfaces (IMPORTS, line 6)
- find_criteria.BWAllChannelFindCriteria -> IEntityFindCriteria (INHERITS, line 8)
- find_criteria.BWPrbChannelFindCriteria -> IEntityFindCriteria (INHERITS, line 14)
- find_criteria.BWLazyChannelFindCriteria -> IEntityFindCriteria (INHERITS, line 24)
- find_criteria.BWActiveChannelFindCriteria -> IEntityFindCriteria (INHERITS, line 38)
- find_criteria.BWClanChannelFindCriteria -> IEntityFindCriteria (INHERITS, line 48)
- find_criteria.BWLobbyChannelFindCriteria -> IEntityFindCriteria (INHERITS, line 54)
- find_criteria.BWBattleChannelFindCriteria -> IEntityFindCriteria (INHERITS, line 60)
- find_criteria.BWBattleTeamChannelFindCriteria -> IEntityFindCriteria (INHERITS, line 66)

## Function and method calls

- BWAllChannelFindCriteria.filter -> entity.getProtoType (line 11)
- BWPrbChannelFindCriteria.__init__ -> super().__init__ (line 17)
- BWPrbChannelFindCriteria.__init__ -> super (line 17)
- BWPrbChannelFindCriteria.filter -> entity.getProtoType (line 21)
- BWPrbChannelFindCriteria.filter -> entity.getProtoData (line 21)
- BWLazyChannelFindCriteria.__init__ -> super().__init__ (line 27)
- BWLazyChannelFindCriteria.__init__ -> super (line 27)
- BWLazyChannelFindCriteria.__init__ -> hasattr (line 28)
- BWLazyChannelFindCriteria.__init__ -> self.__channelsNames.append (line 32)
- BWLazyChannelFindCriteria.filter -> entity.getProtoType (line 35)
- BWLazyChannelFindCriteria.filter -> entity.getName (line 35)
- BWActiveChannelFindCriteria.filter -> entity.getProtoType (line 41)
- BWActiveChannelFindCriteria.filter -> entity.getProtoData (line 43)
- BWActiveChannelFindCriteria.filter -> entity.isJoined (line 45)
- BWActiveChannelFindCriteria.filter -> entity.getName (line 45)
- BWClanChannelFindCriteria.filter -> entity.getProtoType (line 51)
- BWClanChannelFindCriteria.filter -> entity.getProtoData (line 51)
- BWLobbyChannelFindCriteria.filter -> entity.getProtoType (line 57)
- BWLobbyChannelFindCriteria.filter -> entity.getProtoData (line 57)
- BWBattleChannelFindCriteria.filter -> entity.getProtoType (line 63)
- BWBattleChannelFindCriteria.filter -> entity.getProtoData (line 63)
- BWBattleTeamChannelFindCriteria.filter -> entity.getProtoType (line 70)
- BWBattleTeamChannelFindCriteria.filter -> entity.getProtoData (line 71)

## Attribute access

- entity.getProtoType [LOAD] (line 11)
- PROTO_TYPE.BW [LOAD] (line 11)
- super().__init__ [LOAD] (line 17)
- self.__prbFlag [STORE] (line 18)
- entity.getProtoType [LOAD] (line 21)
- PROTO_TYPE.BW [LOAD] (line 21)
- self.__prbFlag [LOAD] (line 21)
- entity.getProtoData().flags [LOAD] (line 21)
- entity.getProtoData [LOAD] (line 21)
- super().__init__ [LOAD] (line 27)
- self.__channelsNames [STORE] (line 29)
- self.__channelsNames [STORE] (line 31)
- self.__channelsNames.append [LOAD] (line 32)
- self.__channelsNames [LOAD] (line 32)
- entity.getProtoType [LOAD] (line 35)
- PROTO_TYPE.BW [LOAD] (line 35)
- entity.getName [LOAD] (line 35)
- self.__channelsNames [LOAD] (line 35)
- entity.getProtoType [LOAD] (line 41)
- PROTO_TYPE.BW [LOAD] (line 41)
- entity.getProtoData [LOAD] (line 43)
- data.flags [LOAD] (line 44)
- entity.isJoined [LOAD] (line 45)
- chat_shared.CHAT_CHANNEL_BATTLE [LOAD] (line 45)
- chat_shared.CHAT_CHANNEL_PREBATTLE [LOAD] (line 45)
- chat_shared.CHAT_CHANNEL_TRAINING [LOAD] (line 45)
- entity.getName [LOAD] (line 45)
- LAZY_CHANNEL.ALL [LOAD] (line 45)
- entity.getProtoType [LOAD] (line 51)
- PROTO_TYPE.BW [LOAD] (line 51)
- entity.getProtoData().flags [LOAD] (line 51)
- entity.getProtoData [LOAD] (line 51)
- chat_shared.CHAT_CHANNEL_CLAN [LOAD] (line 51)
- entity.getProtoType [LOAD] (line 57)
- PROTO_TYPE.BW [LOAD] (line 57)
- entity.getProtoData().flags [LOAD] (line 57)
- entity.getProtoData [LOAD] (line 57)
- chat_shared.CHAT_CHANNEL_BATTLE [LOAD] (line 57)
- entity.getProtoType [LOAD] (line 63)
- PROTO_TYPE.BW [LOAD] (line 63)
- entity.getProtoData().flags [LOAD] (line 63)
- entity.getProtoData [LOAD] (line 63)
- chat_shared.CHAT_CHANNEL_BATTLE [LOAD] (line 63)
- entity.getProtoType [LOAD] (line 70)
- PROTO_TYPE.BW [LOAD] (line 70)
- entity.getProtoData().flags [LOAD] (line 71)
- entity.getProtoData [LOAD] (line 71)
- chat_shared.CHAT_CHANNEL_BATTLE [LOAD] (line 72)
- chat_shared.CHAT_CHANNEL_BATTLE_TEAM [LOAD] (line 72)

## Control flow and exception handling

- RETURN in BWAllChannelFindCriteria.filter (line 11)
- ATTRIBUTE_ASSIGNMENT in BWPrbChannelFindCriteria.__init__ (line 18)
- RETURN in BWPrbChannelFindCriteria.filter (line 21)
- IF in BWLazyChannelFindCriteria.__init__ (line 28)
- ATTRIBUTE_ASSIGNMENT in BWLazyChannelFindCriteria.__init__ (line 29)
- ATTRIBUTE_ASSIGNMENT in BWLazyChannelFindCriteria.__init__ (line 31)
- RETURN in BWLazyChannelFindCriteria.filter (line 35)
- IF in BWActiveChannelFindCriteria.filter (line 41)
- RETURN in BWActiveChannelFindCriteria.filter (line 42)
- RETURN in BWActiveChannelFindCriteria.filter (line 45)
- RETURN in BWClanChannelFindCriteria.filter (line 51)
- RETURN in BWLobbyChannelFindCriteria.filter (line 57)
- RETURN in BWBattleChannelFindCriteria.filter (line 63)
- IF in BWBattleTeamChannelFindCriteria.filter (line 70)
- RETURN in BWBattleTeamChannelFindCriteria.filter (line 72)
- RETURN in BWBattleTeamChannelFindCriteria.filter (line 73)

## Name references

- entity in BWAllChannelFindCriteria.filter (line 11)
- PROTO_TYPE in BWAllChannelFindCriteria.filter (line 11)
- super in BWPrbChannelFindCriteria.__init__ (line 17)
- BWPrbChannelFindCriteria in BWPrbChannelFindCriteria.__init__ (line 17)
- self in BWPrbChannelFindCriteria.__init__ (line 17)
- self in BWPrbChannelFindCriteria.__init__ (line 18)
- PREBATTLE_TYPE_CHAT_FLAG in BWPrbChannelFindCriteria.__init__ (line 18)
- prbType in BWPrbChannelFindCriteria.__init__ (line 18)
- entity in BWPrbChannelFindCriteria.filter (line 21)
- PROTO_TYPE in BWPrbChannelFindCriteria.filter (line 21)
- self in BWPrbChannelFindCriteria.filter (line 21)
- entity in BWPrbChannelFindCriteria.filter (line 21)
- super in BWLazyChannelFindCriteria.__init__ (line 27)
- BWLazyChannelFindCriteria in BWLazyChannelFindCriteria.__init__ (line 27)
- self in BWLazyChannelFindCriteria.__init__ (line 27)
- hasattr in BWLazyChannelFindCriteria.__init__ (line 28)
- criteria in BWLazyChannelFindCriteria.__init__ (line 28)
- self in BWLazyChannelFindCriteria.__init__ (line 29)
- criteria in BWLazyChannelFindCriteria.__init__ (line 29)
- self in BWLazyChannelFindCriteria.__init__ (line 31)
- self in BWLazyChannelFindCriteria.__init__ (line 32)
- criteria in BWLazyChannelFindCriteria.__init__ (line 32)
- entity in BWLazyChannelFindCriteria.filter (line 35)
- PROTO_TYPE in BWLazyChannelFindCriteria.filter (line 35)
- entity in BWLazyChannelFindCriteria.filter (line 35)
- self in BWLazyChannelFindCriteria.filter (line 35)
- entity in BWActiveChannelFindCriteria.filter (line 41)
- PROTO_TYPE in BWActiveChannelFindCriteria.filter (line 41)
- False in BWActiveChannelFindCriteria.filter (line 42)
- entity in BWActiveChannelFindCriteria.filter (line 43)
- data in BWActiveChannelFindCriteria.filter (line 44)
- entity in BWActiveChannelFindCriteria.filter (line 45)
- flags in BWActiveChannelFindCriteria.filter (line 45)
- chat_shared in BWActiveChannelFindCriteria.filter (line 45)
- flags in BWActiveChannelFindCriteria.filter (line 45)
- chat_shared in BWActiveChannelFindCriteria.filter (line 45)
- flags in BWActiveChannelFindCriteria.filter (line 45)
- chat_shared in BWActiveChannelFindCriteria.filter (line 45)
- entity in BWActiveChannelFindCriteria.filter (line 45)
- LAZY_CHANNEL in BWActiveChannelFindCriteria.filter (line 45)
- entity in BWClanChannelFindCriteria.filter (line 51)
- PROTO_TYPE in BWClanChannelFindCriteria.filter (line 51)
- entity in BWClanChannelFindCriteria.filter (line 51)
- chat_shared in BWClanChannelFindCriteria.filter (line 51)
- entity in BWLobbyChannelFindCriteria.filter (line 57)
- PROTO_TYPE in BWLobbyChannelFindCriteria.filter (line 57)
- entity in BWLobbyChannelFindCriteria.filter (line 57)
- chat_shared in BWLobbyChannelFindCriteria.filter (line 57)
- entity in BWBattleChannelFindCriteria.filter (line 63)
- PROTO_TYPE in BWBattleChannelFindCriteria.filter (line 63)
- entity in BWBattleChannelFindCriteria.filter (line 63)
- chat_shared in BWBattleChannelFindCriteria.filter (line 63)
- False in BWBattleTeamChannelFindCriteria.filter (line 69)
- entity in BWBattleTeamChannelFindCriteria.filter (line 70)
- PROTO_TYPE in BWBattleTeamChannelFindCriteria.filter (line 70)
- entity in BWBattleTeamChannelFindCriteria.filter (line 71)
- flags in BWBattleTeamChannelFindCriteria.filter (line 72)
- chat_shared in BWBattleTeamChannelFindCriteria.filter (line 72)
- flags in BWBattleTeamChannelFindCriteria.filter (line 72)
- chat_shared in BWBattleTeamChannelFindCriteria.filter (line 72)
- result in BWBattleTeamChannelFindCriteria.filter (line 73)
