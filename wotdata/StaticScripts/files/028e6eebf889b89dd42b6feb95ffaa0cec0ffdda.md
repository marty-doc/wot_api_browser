# Static script analysis

- Source: scripts/client/gui/shared/SoundEffectsId.pyc
- Source type: loose
- Package: 
- SHA-1: 0d8431fb32627b0012074677872f6aff30a3fad7
- Status: **BYTECODE_DECOMPILED**
- Module: SoundEffectsId

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- SoundEffectsId — class (line 5)
  - Bases: CONST_CONTAINER
- SoundEffectsId.SPEND_DEFAULT_SOUND — assignment (line 6)
- SoundEffectsId.SPEND_CREDITS_GOLD — assignment (line 7)
- SoundEffectsId.SPEND_CREDITS — assignment (line 8)
- SoundEffectsId.SPEND_GOLD — assignment (line 9)
- SoundEffectsId.SPEND_CRYSTAL — assignment (line 10)
- SoundEffectsId.SPEND_EVENT_COIN — assignment (line 11)
- SoundEffectsId.EARN_DEFAULT_SOUND — assignment (line 12)
- SoundEffectsId.EARN_CREDITS_GOLD — assignment (line 13)
- SoundEffectsId.EARN_CREDITS — assignment (line 14)
- SoundEffectsId.EARN_GOLD — assignment (line 15)
- SoundEffectsId.EARN_CRYSTAL — assignment (line 16)
- SoundEffectsId.EARN_EVENT_COIN — assignment (line 17)
- SoundEffectsId.EARN_EQUIP_COIN — assignment (line 18)
- SoundEffectsId.TRANSPORT_ENTER — assignment (line 19)
- SoundEffectsId.TRANSPORT_EXIT — assignment (line 20)
- SoundEffectsId.TRANSPORT_FIRST_STEP — assignment (line 21)
- SoundEffectsId.TRANSPORT_NEXT_STEP — assignment (line 22)
- SoundEffectsId.TRANSPORT_APPROVE — assignment (line 23)
- SoundEffectsId.ACTIVATE_REQUISITION — assignment (line 24)
- SoundEffectsId.ACTIVATE_EVACUATION — assignment (line 25)
- SoundEffectsId.ACTIVATE_HEAVY_TRUCKS — assignment (line 26)
- SoundEffectsId.ACTIVATE_MILITARY_MANEUVERS — assignment (line 27)
- SoundEffectsId.ACTIVATE_ADDITIONAL_BRIEFING — assignment (line 28)
- SoundEffectsId.ACTIVATE_TACTICAL_TRAINING — assignment (line 29)
- SoundEffectsId.ACTIVATE_BATTLE_PAYMENTS — assignment (line 30)
- SoundEffectsId.ACTIVATE_SPECIALMISSION — assignment (line 31)
- SoundEffectsId.END_BUILDING_PROCESS_POSTFIX — assignment (line 32)
- SoundEffectsId.ACTIVATE_DEFENCE_PERIOD — assignment (line 33)
- SoundEffectsId.DEACTIVATE_DEFENCE_PERIOD — assignment (line 34)
- SoundEffectsId.ENEMY_DIRECTION_SELECTED — assignment (line 35)
- SoundEffectsId.ENEMY_DIRECTION_HOVER — assignment (line 36)
- SoundEffectsId.MY_DIRECTION_SELECTED — assignment (line 37)
- SoundEffectsId.FORT_CLAN_WAR_DECLARED — assignment (line 38)
- SoundEffectsId.BATTLE_ROOM_TIMER_ALERT — assignment (line 39)
- SoundEffectsId._FORT_CLAN_WAR_RESULT_PREFIX — assignment (line 40)
- SoundEffectsId.CS_ANIMATION_LEAGUE_UP — assignment (line 41)
- SoundEffectsId.CS_ANIMATION_LEAGUE_DOWN — assignment (line 42)
- SoundEffectsId.CS_ANIMATION_DIVISION_UP — assignment (line 43)
- SoundEffectsId.CS_ANIMATION_DIVISION_UP_ALT — assignment (line 44)
- SoundEffectsId.CS_ANIMATION_DIVISION_DOWN — assignment (line 45)
- SoundEffectsId.DYN_SQUAD_STARTING_DYNAMIC_PLATOON — assignment (line 46)
- SoundEffectsId.SELECT_RADIAL_BUTTON — assignment (line 47)
- SoundEffectsId.RUDY_DOG — assignment (line 48)
- SoundEffectsId.getEndBuildingProcess — classmethod (line 50)
  - Arguments: cls; buildingID
  - Decorators: Name(id='classmethod', ctx=Load())
- SoundEffectsId.getEndBuildingProcess.result — assignment (line 52)
- SoundEffectsId.getFortClanWarResult — classmethod (line 55)
  - Arguments: cls; battleResult
  - Decorators: Name(id='classmethod', ctx=Load())
- SoundEffectsId.getFortClanWarResult.result — assignment (line 57)

## Imports and inheritance

- SoundEffectsId -> __future__ (IMPORTS, line 2)
- SoundEffectsId -> shared_utils (IMPORTS, line 3)
- SoundEffectsId.SoundEffectsId -> CONST_CONTAINER (INHERITS, line 5)

## Function and method calls


## Attribute access

- cls.END_BUILDING_PROCESS_POSTFIX [LOAD] (line 52)
- cls._FORT_CLAN_WAR_RESULT_PREFIX [LOAD] (line 57)

## Control flow and exception handling

- RETURN in SoundEffectsId.getEndBuildingProcess (line 53)
- RETURN in SoundEffectsId.getFortClanWarResult (line 58)

## Name references

- buildingID in SoundEffectsId.getEndBuildingProcess (line 52)
- cls in SoundEffectsId.getEndBuildingProcess (line 52)
- result in SoundEffectsId.getEndBuildingProcess (line 53)
- cls in SoundEffectsId.getFortClanWarResult (line 57)
- battleResult in SoundEffectsId.getFortClanWarResult (line 57)
- result in SoundEffectsId.getFortClanWarResult (line 58)
