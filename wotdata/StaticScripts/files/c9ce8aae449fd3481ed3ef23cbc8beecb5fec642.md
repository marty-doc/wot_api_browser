# Static script analysis

- Source: scripts/client/last_stand/gui/server_events/bonuses.py
- Source type: loose
- Package: 
- SHA-1: e84b7764463c258f4e57a506d3feb4fc124f058d
- Status: **SOURCE_PARSED**
- Module: bonuses

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- boosterTokenChecker — function (line 6)
  - Arguments: tokenID
- BoosterTokenBonus — class (line 10)
  - Bases: TokensBonus
- BoosterTokenBonus.__init__ — method (line 12)
  - Arguments: self; name; value; isCompensation; ctx
  - Defaults: Name(id='False', ctx=Load()); Name(id='None', ctx=Load())
- BoosterTokenBonus.isShowInGUI — method (line 15)
  - Arguments: self
- progressPointTokenChecker — function (line 19)
  - Arguments: tokenID
- ProgressPointTokenBonus — class (line 23)
  - Bases: TokensBonus
- ProgressPointTokenBonus.__init__ — method (line 25)
  - Arguments: self; name; value; isCompensation; ctx
  - Defaults: Name(id='False', ctx=Load()); Name(id='None', ctx=Load())
- ProgressPointTokenBonus.isShowInGUI — method (line 28)
  - Arguments: self

## Imports and inheritance

- bonuses -> __future__ (IMPORTS, line 2)
- bonuses -> gui.server_events.bonuses (IMPORTS, line 3)
- bonuses -> last_stand_common.last_stand_constants (IMPORTS, line 4)
- bonuses.BoosterTokenBonus -> TokensBonus (INHERITS, line 10)
- bonuses.ProgressPointTokenBonus -> TokensBonus (INHERITS, line 23)

## Function and method calls

- boosterTokenChecker -> tokenID.startswith (line 7)
- BoosterTokenBonus.__init__ -> super().__init__ (line 13)
- BoosterTokenBonus.__init__ -> super (line 13)
- ProgressPointTokenBonus.__init__ -> super().__init__ (line 26)
- ProgressPointTokenBonus.__init__ -> super (line 26)
- ProgressPointTokenBonus.__init__ -> value.get (line 26)

## Attribute access

- tokenID.startswith [LOAD] (line 7)
- BoostersSettings.TOKEN_PREFIX [LOAD] (line 7)
- super().__init__ [LOAD] (line 13)
- BoostersSettings.BONUS_NAME [LOAD] (line 13)
- ProgressPointsSettings.TOKEN [LOAD] (line 20)
- super().__init__ [LOAD] (line 26)
- ProgressPointsSettings.BONUS_NAME [LOAD] (line 26)
- value.get [LOAD] (line 26)
- ProgressPointsSettings.TOKEN [LOAD] (line 26)

## Control flow and exception handling

- RETURN in boosterTokenChecker (line 7)
- RETURN in BoosterTokenBonus.isShowInGUI (line 16)
- RETURN in progressPointTokenChecker (line 20)
- RETURN in ProgressPointTokenBonus.isShowInGUI (line 29)

## Name references

- tokenID in boosterTokenChecker (line 7)
- BoostersSettings in boosterTokenChecker (line 7)
- super in BoosterTokenBonus.__init__ (line 13)
- TokensBonus in BoosterTokenBonus.__init__ (line 13)
- self in BoosterTokenBonus.__init__ (line 13)
- BoostersSettings in BoosterTokenBonus.__init__ (line 13)
- value in BoosterTokenBonus.__init__ (line 13)
- isCompensation in BoosterTokenBonus.__init__ (line 13)
- ctx in BoosterTokenBonus.__init__ (line 13)
- True in BoosterTokenBonus.isShowInGUI (line 16)
- tokenID in progressPointTokenChecker (line 20)
- ProgressPointsSettings in progressPointTokenChecker (line 20)
- super in ProgressPointTokenBonus.__init__ (line 26)
- TokensBonus in ProgressPointTokenBonus.__init__ (line 26)
- self in ProgressPointTokenBonus.__init__ (line 26)
- ProgressPointsSettings in ProgressPointTokenBonus.__init__ (line 26)
- value in ProgressPointTokenBonus.__init__ (line 26)
- ProgressPointsSettings in ProgressPointTokenBonus.__init__ (line 26)
- isCompensation in ProgressPointTokenBonus.__init__ (line 26)
- ctx in ProgressPointTokenBonus.__init__ (line 26)
- True in ProgressPointTokenBonus.isShowInGUI (line 29)
