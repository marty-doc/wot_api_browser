# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_team_stats_model.pyc
- Source type: loose
- Package: 
- SHA-1: 9cc76a66c3ce48a646e740c643c27c85e770c8f0
- Status: **BYTECODE_DECOMPILED**
- Module: random_team_stats_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- RandomColumnType — class (line 7)
  - Bases: Enum
- RandomColumnType.SQUAD — assignment (line 8)
- RandomColumnType.PLAYER — assignment (line 9)
- RandomColumnType.DAMAGE — assignment (line 10)
- RandomColumnType.FRAG — assignment (line 11)
- RandomColumnType.XP — assignment (line 12)
- RandomColumnType.VEHICLE — assignment (line 13)
- RandomColumnType.MEDAL — assignment (line 14)
- RandomTeamStatsModel — class (line 17)
  - Bases: TeamStatsModel
- RandomTeamStatsModel.__slots__ — assignment (line 18)
- RandomTeamStatsModel.__init__ — method (line 20)
  - Arguments: self; properties; commands
  - Defaults: Num(n=8); Num(n=1)
- RandomTeamStatsModel.getAllies — method (line 23)
  - Arguments: self
- RandomTeamStatsModel.setAllies — method (line 26)
  - Arguments: self; value
- RandomTeamStatsModel.getAlliesType — staticmethod (line 29)
  - Decorators: Name(id='staticmethod', ctx=Load())
- RandomTeamStatsModel.getEnemies — method (line 33)
  - Arguments: self
- RandomTeamStatsModel.setEnemies — method (line 36)
  - Arguments: self; value
- RandomTeamStatsModel.getEnemiesType — staticmethod (line 39)
  - Decorators: Name(id='staticmethod', ctx=Load())
- RandomTeamStatsModel.getSortingColumn — method (line 43)
  - Arguments: self
- RandomTeamStatsModel.setSortingColumn — method (line 46)
  - Arguments: self; value
- RandomTeamStatsModel._initialize — method (line 49)
  - Arguments: self

## Imports and inheritance

- random_team_stats_model -> enum (IMPORTS, line 2)
- random_team_stats_model -> frameworks.wulf (IMPORTS, line 3)
- random_team_stats_model -> gui.impl.gen.view_models.views.lobby.battle_results.random.random_player_model (IMPORTS, line 4)
- random_team_stats_model -> gui.impl.gen.view_models.views.lobby.battle_results.team_stats_model (IMPORTS, line 5)
- random_team_stats_model.RandomColumnType -> Enum (INHERITS, line 7)
- random_team_stats_model.RandomTeamStatsModel -> TeamStatsModel (INHERITS, line 17)

## Function and method calls

- RandomTeamStatsModel.__init__ -> super().__init__ (line 21)
- RandomTeamStatsModel.__init__ -> super (line 21)
- RandomTeamStatsModel.getAllies -> self._getArray (line 24)
- RandomTeamStatsModel.setAllies -> self._setArray (line 27)
- RandomTeamStatsModel.getEnemies -> self._getArray (line 34)
- RandomTeamStatsModel.setEnemies -> self._setArray (line 37)
- RandomTeamStatsModel.getSortingColumn -> RandomColumnType (line 44)
- RandomTeamStatsModel.getSortingColumn -> self._getString (line 44)
- RandomTeamStatsModel.setSortingColumn -> self._setString (line 47)
- RandomTeamStatsModel._initialize -> super()._initialize (line 50)
- RandomTeamStatsModel._initialize -> super (line 50)
- RandomTeamStatsModel._initialize -> self._addArrayProperty (line 51)
- RandomTeamStatsModel._initialize -> Array (line 51)
- RandomTeamStatsModel._initialize -> self._addArrayProperty (line 52)
- RandomTeamStatsModel._initialize -> Array (line 52)
- RandomTeamStatsModel._initialize -> self._addStringProperty (line 53)

## Attribute access

- super().__init__ [LOAD] (line 21)
- self._getArray [LOAD] (line 24)
- self._setArray [LOAD] (line 27)
- self._getArray [LOAD] (line 34)
- self._setArray [LOAD] (line 37)
- self._getString [LOAD] (line 44)
- self._setString [LOAD] (line 47)
- value.value [LOAD] (line 47)
- super()._initialize [LOAD] (line 50)
- self._addArrayProperty [LOAD] (line 51)
- self._addArrayProperty [LOAD] (line 52)
- self._addStringProperty [LOAD] (line 53)
- RandomColumnType.PLAYER.value [LOAD] (line 53)
- RandomColumnType.PLAYER [LOAD] (line 53)

## Control flow and exception handling

- RETURN in RandomTeamStatsModel.getAllies (line 24)
- RETURN in RandomTeamStatsModel.getAlliesType (line 31)
- RETURN in RandomTeamStatsModel.getEnemies (line 34)
- RETURN in RandomTeamStatsModel.getEnemiesType (line 41)
- RETURN in RandomTeamStatsModel.getSortingColumn (line 44)

## Name references

- super in RandomTeamStatsModel.__init__ (line 21)
- RandomTeamStatsModel in RandomTeamStatsModel.__init__ (line 21)
- self in RandomTeamStatsModel.__init__ (line 21)
- properties in RandomTeamStatsModel.__init__ (line 21)
- commands in RandomTeamStatsModel.__init__ (line 21)
- self in RandomTeamStatsModel.getAllies (line 24)
- self in RandomTeamStatsModel.setAllies (line 27)
- value in RandomTeamStatsModel.setAllies (line 27)
- RandomPlayerModel in RandomTeamStatsModel.getAlliesType (line 31)
- self in RandomTeamStatsModel.getEnemies (line 34)
- self in RandomTeamStatsModel.setEnemies (line 37)
- value in RandomTeamStatsModel.setEnemies (line 37)
- RandomPlayerModel in RandomTeamStatsModel.getEnemiesType (line 41)
- RandomColumnType in RandomTeamStatsModel.getSortingColumn (line 44)
- self in RandomTeamStatsModel.getSortingColumn (line 44)
- self in RandomTeamStatsModel.setSortingColumn (line 47)
- value in RandomTeamStatsModel.setSortingColumn (line 47)
- super in RandomTeamStatsModel._initialize (line 50)
- RandomTeamStatsModel in RandomTeamStatsModel._initialize (line 50)
- self in RandomTeamStatsModel._initialize (line 50)
- self in RandomTeamStatsModel._initialize (line 51)
- Array in RandomTeamStatsModel._initialize (line 51)
- self in RandomTeamStatsModel._initialize (line 52)
- Array in RandomTeamStatsModel._initialize (line 52)
- self in RandomTeamStatsModel._initialize (line 53)
- RandomColumnType in RandomTeamStatsModel._initialize (line 53)
