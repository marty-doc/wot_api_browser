# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/lobby/special_mode_battle/prime_time_view.pyc
- Source type: loose
- Package: 
- SHA-1: 4e341ffbb32a13ea1375c3584a205ed0e116ed84
- Status: **BYTECODE_DECOMPILED**
- Module: prime_time_view

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- LocaleData — assignment (line 11)
- ImgsData — assignment (line 12)
- SpecialModePrimeTimeView — class (line 14)
  - Bases: PrimeTimeViewBase
- SpecialModePrimeTimeView._getLocaleData — method (line 16)
  - Arguments: self
- SpecialModePrimeTimeView._getImgsData — method (line 19)
  - Arguments: self
- SpecialModePrimeTimeView._getAllServersDP — method (line 22)
  - Arguments: self
- SpecialModePrimeTimeView._getAllServersDP.primeTimesForDay — assignment (line 23)
- SpecialModePrimeTimeView._prepareData — method (line 26)
  - Arguments: self; serverList; serverName; serverTimeLeft
- SpecialModePrimeTimeView._prepareData.timeLeftStr — assignment (line 30)
- SpecialModePrimeTimeView._prepareData.status — assignment (line 31)
- SpecialModePrimeTimeView._prepareData.mainBackground — assignment (line 32)
- SpecialModePrimeTimeView._prepareData.title — assignment (line 33)
- SpecialModePrimeTimeView._prepareData.applyButtonLabel — assignment (line 34)
- SpecialModePrimeTimeView._prepareData.status — assignment (line 36)
- SpecialModePrimeTimeView._prepareData.mainBackground — assignment (line 37)
- SpecialModePrimeTimeView._prepareData.title — assignment (line 38)
- SpecialModePrimeTimeView._prepareData.applyButtonLabel — assignment (line 39)
- SpecialModePrimeTimeView._getPrbActionName — method (line 47)
  - Arguments: self; isEnabled
- SpecialModePrimeTimeView._getEndSeasonTime — method (line 50)
  - Arguments: self
- SpecialModePrimeTimeView._getTimeLeft — method (line 53)
  - Arguments: self; pID
- SpecialModePrimeTimeView._getTimeLeft.primeTime — assignment (line 54)

## Imports and inheritance

- prime_time_view -> __future__ (IMPORTS, line 2)
- prime_time_view -> time (IMPORTS, line 3)
- prime_time_view -> collections (IMPORTS, line 4)
- prime_time_view -> gui.Scaleform (IMPORTS, line 5)
- prime_time_view -> gui.Scaleform.daapi.view.lobby.prime_time_view_base (IMPORTS, line 6)
- prime_time_view -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider (IMPORTS, line 7)
- prime_time_view -> gui.shared.formatters (IMPORTS, line 8)
- prime_time_view -> helpers (IMPORTS, line 9)
- prime_time_view -> helpers.i18n (IMPORTS, line 10)
- prime_time_view.SpecialModePrimeTimeView -> PrimeTimeViewBase (INHERITS, line 14)

## Function and method calls

- prime_time_view -> namedtuple (line 11)
- prime_time_view -> namedtuple (line 12)
- SpecialModePrimeTimeView._getAllServersDP -> self._getController().getPrimeTimesForDay (line 23)
- SpecialModePrimeTimeView._getAllServersDP -> self._getController (line 23)
- SpecialModePrimeTimeView._getAllServersDP -> time.time (line 23)
- SpecialModePrimeTimeView._getAllServersDP -> PrimeTimesServersDataProvider (line 24)
- SpecialModePrimeTimeView._prepareData -> self._getLocaleData (line 27)
- SpecialModePrimeTimeView._prepareData -> self._getImgsData (line 28)
- SpecialModePrimeTimeView._prepareData -> time_utils.getTillTimeString (line 30)
- SpecialModePrimeTimeView._prepareData -> text_styles.main (line 31)
- SpecialModePrimeTimeView._prepareData -> _ms (line 31)
- SpecialModePrimeTimeView._prepareData -> text_styles.warning (line 31)
- SpecialModePrimeTimeView._prepareData -> text_styles.epicTitle (line 33)
- SpecialModePrimeTimeView._prepareData -> _ms (line 34)
- SpecialModePrimeTimeView._prepareData -> format (line 36)
- SpecialModePrimeTimeView._prepareData -> icons.alert (line 36)
- SpecialModePrimeTimeView._prepareData -> text_styles.alert (line 36)
- SpecialModePrimeTimeView._prepareData -> text_styles.main (line 36)
- SpecialModePrimeTimeView._prepareData -> text_styles.epicTitle (line 38)
- SpecialModePrimeTimeView._prepareData -> _ms (line 39)
- SpecialModePrimeTimeView._prepareData -> len (line 44)
- SpecialModePrimeTimeView._getPrbActionName -> self._getPrbForcedActionName (line 48)
- SpecialModePrimeTimeView._getTimeLeft -> self._getController().getPrimeTimes().get (line 54)
- SpecialModePrimeTimeView._getTimeLeft -> self._getController().getPrimeTimes (line 54)
- SpecialModePrimeTimeView._getTimeLeft -> self._getController (line 54)
- SpecialModePrimeTimeView._getTimeLeft -> primeTime.getAvailability (line 57)
- SpecialModePrimeTimeView._getTimeLeft -> time_utils.getCurrentLocalServerTimestamp (line 57)
- SpecialModePrimeTimeView._getTimeLeft -> self._getEndSeasonTime (line 57)

## Attribute access

- self._getController().getPrimeTimesForDay [LOAD] (line 23)
- self._getController [LOAD] (line 23)
- time.time [LOAD] (line 23)
- self._getLocaleData [LOAD] (line 27)
- self._getImgsData [LOAD] (line 28)
- self._isEnabled [LOAD] (line 29)
- time_utils.getTillTimeString [LOAD] (line 30)
- MENU.HEADERBUTTONS_BATTLE_TYPES_RANKED_AVAILABILITY [LOAD] (line 30)
- text_styles.main [LOAD] (line 31)
- text_styles.warning [LOAD] (line 31)
- text_styles.epicTitle [LOAD] (line 33)
- format [LOAD] (line 36)
- icons.alert [LOAD] (line 36)
- text_styles.alert [LOAD] (line 36)
- text_styles.main [LOAD] (line 36)
- text_styles.epicTitle [LOAD] (line 38)
- self._getPrbForcedActionName [LOAD] (line 48)
- self._getController().getPrimeTimes().get [LOAD] (line 54)
- self._getController().getPrimeTimes [LOAD] (line 54)
- self._getController [LOAD] (line 54)
- primeTime.getAvailability [LOAD] (line 57)
- time_utils.getCurrentLocalServerTimestamp [LOAD] (line 57)
- self._getEndSeasonTime [LOAD] (line 57)

## Control flow and exception handling

- RAISE in SpecialModePrimeTimeView._getLocaleData (line 17)
- RAISE in SpecialModePrimeTimeView._getImgsData (line 20)
- RETURN in SpecialModePrimeTimeView._getAllServersDP (line 24)
- IF in SpecialModePrimeTimeView._prepareData (line 29)
- RETURN in SpecialModePrimeTimeView._prepareData (line 40)
- RETURN in SpecialModePrimeTimeView._getPrbActionName (line 48)
- RAISE in SpecialModePrimeTimeView._getEndSeasonTime (line 51)
- IF in SpecialModePrimeTimeView._getTimeLeft (line 55)
- RETURN in SpecialModePrimeTimeView._getTimeLeft (line 56)
- RETURN in SpecialModePrimeTimeView._getTimeLeft (line 58)

## Name references

- namedtuple in prime_time_view (line 11)
- namedtuple in prime_time_view (line 12)
- NotImplementedError in SpecialModePrimeTimeView._getLocaleData (line 17)
- NotImplementedError in SpecialModePrimeTimeView._getImgsData (line 20)
- self in SpecialModePrimeTimeView._getAllServersDP (line 23)
- time in SpecialModePrimeTimeView._getAllServersDP (line 23)
- False in SpecialModePrimeTimeView._getAllServersDP (line 23)
- PrimeTimesServersDataProvider in SpecialModePrimeTimeView._getAllServersDP (line 24)
- primeTimesForDay in SpecialModePrimeTimeView._getAllServersDP (line 24)
- self in SpecialModePrimeTimeView._prepareData (line 27)
- self in SpecialModePrimeTimeView._prepareData (line 28)
- self in SpecialModePrimeTimeView._prepareData (line 29)
- time_utils in SpecialModePrimeTimeView._prepareData (line 30)
- serverTimeLeft in SpecialModePrimeTimeView._prepareData (line 30)
- MENU in SpecialModePrimeTimeView._prepareData (line 30)
- text_styles in SpecialModePrimeTimeView._prepareData (line 31)
- _ms in SpecialModePrimeTimeView._prepareData (line 31)
- enableTitle in SpecialModePrimeTimeView._prepareData (line 31)
- serverName in SpecialModePrimeTimeView._prepareData (line 31)
- text_styles in SpecialModePrimeTimeView._prepareData (line 31)
- timeLeftStr in SpecialModePrimeTimeView._prepareData (line 31)
- enableBackground in SpecialModePrimeTimeView._prepareData (line 32)
- text_styles in SpecialModePrimeTimeView._prepareData (line 33)
- enableWelcomeTitle in SpecialModePrimeTimeView._prepareData (line 33)
- _ms in SpecialModePrimeTimeView._prepareData (line 34)
- enableBtnTitle in SpecialModePrimeTimeView._prepareData (line 34)
- icons in SpecialModePrimeTimeView._prepareData (line 36)
- text_styles in SpecialModePrimeTimeView._prepareData (line 36)
- disableStatusTitle in SpecialModePrimeTimeView._prepareData (line 36)
- text_styles in SpecialModePrimeTimeView._prepareData (line 36)
- disableStatusDescr in SpecialModePrimeTimeView._prepareData (line 36)
- disableBackground in SpecialModePrimeTimeView._prepareData (line 37)
- text_styles in SpecialModePrimeTimeView._prepareData (line 38)
- disableTitle in SpecialModePrimeTimeView._prepareData (line 38)
- _ms in SpecialModePrimeTimeView._prepareData (line 39)
- disableBtnTitle in SpecialModePrimeTimeView._prepareData (line 39)
- title in SpecialModePrimeTimeView._prepareData (line 40)
- applyButtonLabel in SpecialModePrimeTimeView._prepareData (line 41)
- mainBackground in SpecialModePrimeTimeView._prepareData (line 42)
- status in SpecialModePrimeTimeView._prepareData (line 43)
- len in SpecialModePrimeTimeView._prepareData (line 44)
- serverList in SpecialModePrimeTimeView._prepareData (line 44)
- True in SpecialModePrimeTimeView._prepareData (line 45)
- self in SpecialModePrimeTimeView._getPrbActionName (line 48)
- NotImplementedError in SpecialModePrimeTimeView._getEndSeasonTime (line 51)
- self in SpecialModePrimeTimeView._getTimeLeft (line 54)
- pID in SpecialModePrimeTimeView._getTimeLeft (line 54)
- primeTime in SpecialModePrimeTimeView._getTimeLeft (line 55)
- primeTime in SpecialModePrimeTimeView._getTimeLeft (line 57)
- time_utils in SpecialModePrimeTimeView._getTimeLeft (line 57)
- self in SpecialModePrimeTimeView._getTimeLeft (line 57)
- timeLeft in SpecialModePrimeTimeView._getTimeLeft (line 58)
