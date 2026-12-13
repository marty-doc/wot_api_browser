# Static script analysis

- Source: scripts/client/story_mode/gui/shared/bonuses_formatters.pyc
- Source type: loose
- Package: 
- SHA-1: 2ce619fcfd3d3bcca6687c4b57d7aa548d6de4a5
- Status: **BYTECODE_DECOMPILED**
- Module: bonuses_formatters

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _IMG_PATH_PREFIX — assignment (line 13)
- getImgPath — function (line 15)
  - Arguments: path
- StoryModeBonusesAwardsComposer — class (line 24)
  - Bases: CurtailingAwardsComposer
- StoryModeBonusesAwardsComposer._packBonus — method (line 26)
  - Arguments: self; bonus; size
  - Defaults: Attribute(value=Name(id='AWARDS_SIZES', ctx=Load()), attr='SMALL', ctx=Load())
- StoryModeBonusesAwardsComposer._packBonuses — method (line 29)
  - Arguments: self; preformattedBonuses; size
- StoryModeBonusesAwardsComposer._packBonuses.sortedRewards — assignment (line 30)
- StoryModeBonusesAwardsComposer._packMergedBonuses — method (line 33)
  - Arguments: self; mergedBonuses; size
  - Defaults: Attribute(value=Name(id='AWARDS_SIZES', ctx=Load()), attr='SMALL', ctx=Load())
- StoryModeBonusesAwardsComposer._packMergedBonuses.mergedBonusCount — assignment (line 34)
- StoryModeBonusesAwardsComposer._packMergedBonuses.imgs — assignment (line 35)
- StoryModeBonusesAwardsComposer._bonusesSortFunction — staticmethod (line 39)
  - Arguments: bonus
  - Decorators: Name(id='staticmethod', ctx=Load())
- StoryModeBonusesAwardsComposer._bonusesSortFunction.name — assignment (line 41)

## Imports and inheritance

- bonuses_formatters -> __future__ (IMPORTS, line 2)
- bonuses_formatters -> typing (IMPORTS, line 3)
- bonuses_formatters -> gui.impl (IMPORTS, line 4)
- bonuses_formatters -> gui.impl.gen (IMPORTS, line 5)
- bonuses_formatters -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters (IMPORTS, line 6)
- bonuses_formatters -> gui.Scaleform.genConsts.TOOLTIPS_CONSTANTS (IMPORTS, line 7)
- bonuses_formatters -> gui.Scaleform.locale.RES_ICONS (IMPORTS, line 8)
- bonuses_formatters -> gui.server_events.awards_formatters (IMPORTS, line 9)
- bonuses_formatters -> story_mode.gui.story_mode_gui_constants (IMPORTS, line 10)
- bonuses_formatters -> gui.server_events.awards_formatters (IMPORTS, line 12)
- bonuses_formatters.StoryModeBonusesAwardsComposer -> CurtailingAwardsComposer (INHERITS, line 24)

## Function and method calls

- getImgPath -> path.startswith (line 18)
- StoryModeBonusesAwardsComposer._packBonuses -> sorted (line 30)
- StoryModeBonusesAwardsComposer._packBonuses -> super()._packBonuses (line 31)
- StoryModeBonusesAwardsComposer._packBonuses -> super (line 31)
- StoryModeBonusesAwardsComposer._packMergedBonuses -> len (line 34)
- StoryModeBonusesAwardsComposer._packMergedBonuses -> RES_ICONS.getBonusIcon (line 35)
- StoryModeBonusesAwardsComposer._packMergedBonuses -> RES_ICONS.getBonusIcon (line 36)
- StoryModeBonusesAwardsComposer._packMergedBonuses -> PreformattedBonus (line 37)
- StoryModeBonusesAwardsComposer._packMergedBonuses -> backport.text (line 37)
- StoryModeBonusesAwardsComposer._packMergedBonuses -> R.strings.marathon.reward.rest (line 37)
- StoryModeBonusesAwardsComposer._packMergedBonuses -> self._getShortBonusesData (line 37)
- StoryModeBonusesAwardsComposer._bonusesSortFunction -> BONUS_ORDER.index (line 43)
- StoryModeBonusesAwardsComposer._bonusesSortFunction -> len (line 44)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 11)
- path.startswith [LOAD] (line 18)
- self._bonusesSortFunction [LOAD] (line 30)
- super()._packBonuses [LOAD] (line 31)
- AWARDS_SIZES.SMALL [LOAD] (line 35)
- AWARDS_SIZES.BIG [LOAD] (line 36)
- RES_ICONS.getBonusIcon [LOAD] (line 35)
- AWARDS_SIZES.SMALL [LOAD] (line 35)
- RES_ICONS.getBonusIcon [LOAD] (line 36)
- AWARDS_SIZES.BIG [LOAD] (line 36)
- backport.text [LOAD] (line 37)
- R.strings.marathon.reward.rest [LOAD] (line 37)
- R.strings.marathon.reward [LOAD] (line 37)
- R.strings.marathon [LOAD] (line 37)
- R.strings [LOAD] (line 37)
- TOOLTIPS_CONSTANTS.ADDITIONAL_AWARDS [LOAD] (line 37)
- self._getShortBonusesData [LOAD] (line 37)
- bonus.bonusName [LOAD] (line 41)
- BONUS_ORDER.index [LOAD] (line 43)

## Control flow and exception handling

- IF in bonuses_formatters (line 11)
- IF in getImgPath (line 16)
- RETURN in getImgPath (line 17)
- IF in getImgPath (line 18)
- RETURN in getImgPath (line 19)
- RETURN in getImgPath (line 21)
- RETURN in StoryModeBonusesAwardsComposer._packBonus (line 27)
- RETURN in StoryModeBonusesAwardsComposer._packBonuses (line 31)
- RETURN in StoryModeBonusesAwardsComposer._packMergedBonuses (line 37)
- IF in StoryModeBonusesAwardsComposer._bonusesSortFunction (line 42)
- RETURN in StoryModeBonusesAwardsComposer._bonusesSortFunction (line 43)
- RETURN in StoryModeBonusesAwardsComposer._bonusesSortFunction (line 44)

## Name references

- typing in bonuses_formatters (line 11)
- path in getImgPath (line 16)
- None in getImgPath (line 16)
- path in getImgPath (line 18)
- path in getImgPath (line 19)
- _IMG_PATH_PREFIX in getImgPath (line 21)
- path in getImgPath (line 21)
- bonus in StoryModeBonusesAwardsComposer._packBonus (line 27)
- sorted in StoryModeBonusesAwardsComposer._packBonuses (line 30)
- preformattedBonuses in StoryModeBonusesAwardsComposer._packBonuses (line 30)
- self in StoryModeBonusesAwardsComposer._packBonuses (line 30)
- super in StoryModeBonusesAwardsComposer._packBonuses (line 31)
- StoryModeBonusesAwardsComposer in StoryModeBonusesAwardsComposer._packBonuses (line 31)
- self in StoryModeBonusesAwardsComposer._packBonuses (line 31)
- sortedRewards in StoryModeBonusesAwardsComposer._packBonuses (line 31)
- size in StoryModeBonusesAwardsComposer._packBonuses (line 31)
- len in StoryModeBonusesAwardsComposer._packMergedBonuses (line 34)
- mergedBonuses in StoryModeBonusesAwardsComposer._packMergedBonuses (line 34)
- AWARDS_SIZES in StoryModeBonusesAwardsComposer._packMergedBonuses (line 35)
- AWARDS_SIZES in StoryModeBonusesAwardsComposer._packMergedBonuses (line 36)
- RES_ICONS in StoryModeBonusesAwardsComposer._packMergedBonuses (line 35)
- AWARDS_SIZES in StoryModeBonusesAwardsComposer._packMergedBonuses (line 35)
- RES_ICONS in StoryModeBonusesAwardsComposer._packMergedBonuses (line 36)
- AWARDS_SIZES in StoryModeBonusesAwardsComposer._packMergedBonuses (line 36)
- PreformattedBonus in StoryModeBonusesAwardsComposer._packMergedBonuses (line 37)
- backport in StoryModeBonusesAwardsComposer._packMergedBonuses (line 37)
- R in StoryModeBonusesAwardsComposer._packMergedBonuses (line 37)
- mergedBonusCount in StoryModeBonusesAwardsComposer._packMergedBonuses (line 37)
- True in StoryModeBonusesAwardsComposer._packMergedBonuses (line 37)
- imgs in StoryModeBonusesAwardsComposer._packMergedBonuses (line 37)
- TOOLTIPS_CONSTANTS in StoryModeBonusesAwardsComposer._packMergedBonuses (line 37)
- self in StoryModeBonusesAwardsComposer._packMergedBonuses (line 37)
- mergedBonuses in StoryModeBonusesAwardsComposer._packMergedBonuses (line 37)
- size in StoryModeBonusesAwardsComposer._packMergedBonuses (line 37)
- bonus in StoryModeBonusesAwardsComposer._bonusesSortFunction (line 41)
- name in StoryModeBonusesAwardsComposer._bonusesSortFunction (line 42)
- BONUS_ORDER in StoryModeBonusesAwardsComposer._bonusesSortFunction (line 42)
- BONUS_ORDER in StoryModeBonusesAwardsComposer._bonusesSortFunction (line 43)
- name in StoryModeBonusesAwardsComposer._bonusesSortFunction (line 43)
- len in StoryModeBonusesAwardsComposer._bonusesSortFunction (line 44)
- BONUS_ORDER in StoryModeBonusesAwardsComposer._bonusesSortFunction (line 44)
