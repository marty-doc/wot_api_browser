# Static script analysis

- Source: scripts/client/helpers/ingame_tournament_helper.pyc
- Source type: loose
- Package: 
- SHA-1: 6c2a08d924181bc362b368c619e53eee2618b063
- Status: **BYTECODE_DECOMPILED**
- Module: ingame_tournament_helper

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- IngameTournamentType — class (line 5)
  - Bases: Enum
- IngameTournamentType.WCI — assignment (line 6)
- IngameTournamentType.OLS — assignment (line 7)
- IngameTournamentState — class (line 10)
  - Bases: Enum
- IngameTournamentState.INTRO — assignment (line 11)
- IngameTournamentState.IN_PROGRESS — assignment (line 12)
- IngameTournamentState.BETWEEN_SHOWMATCHES — assignment (line 13)
- IngameTournamentState.FINISHED — assignment (line 14)
- IngameTournamentBracketType — class (line 17)
  - Bases: Enum
- IngameTournamentBracketType.RR — assignment (line 18)
- IngameTournamentBracketType.DE — assignment (line 19)
- IngameTournamentMatchState — class (line 22)
  - Bases: Enum
- IngameTournamentMatchState.UPCOMING — assignment (line 23)
- IngameTournamentMatchState.IN_LIVE — assignment (line 24)
- IngameTournamentMatchState.COMPLETED — assignment (line 25)
- IngameTournamentUrlType — class (line 28)
  - Bases: Enum
- IngameTournamentUrlType.YOUTUBE — assignment (line 29)
- IngameTournamentUrlType.TWITCH — assignment (line 30)
- IngameTournamentUrlType.DOUYIN — assignment (line 31)
- IngameTournamentUrlType.HUYA — assignment (line 32)
- IngameTournamentLogoSize — class (line 35)
  - Bases: Enum
- IngameTournamentLogoSize.SMALL — assignment (line 36)
- IngameTournamentLogoSize.MEDIUM — assignment (line 37)
- IngameTournamentLogoSize.LARGE — assignment (line 38)
- IngameTournamentLogoSize.EXTRA_LARGE — assignment (line 39)

## Imports and inheritance

- ingame_tournament_helper -> __future__ (IMPORTS, line 2)
- ingame_tournament_helper -> enum (IMPORTS, line 3)
- ingame_tournament_helper.IngameTournamentType -> Enum (INHERITS, line 5)
- ingame_tournament_helper.IngameTournamentState -> Enum (INHERITS, line 10)
- ingame_tournament_helper.IngameTournamentBracketType -> Enum (INHERITS, line 17)
- ingame_tournament_helper.IngameTournamentMatchState -> Enum (INHERITS, line 22)
- ingame_tournament_helper.IngameTournamentUrlType -> Enum (INHERITS, line 28)
- ingame_tournament_helper.IngameTournamentLogoSize -> Enum (INHERITS, line 35)

## Function and method calls


## Attribute access


## Control flow and exception handling


## Name references

