# Static script analysis

- Source: scripts/client/gui/badges/badges_vos.pyc
- Source type: loose
- Package: 
- SHA-1: 780330453dbbbb950d416f5c68b7b4a9af039f7e
- Status: **BYTECODE_DECOMPILED**
- Module: badges_vos

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _UNIQUE_SUFFIX_BADGE_TOOLTIPS — assignment (line 7)
- getSuffixBadgeTooltip — function (line 9)
  - Arguments: badge
- makeBadgeVO — function (line 15)
  - Arguments: badge
- makeSuffixBadgeVO — function (line 26)
  - Arguments: badge
- makeSuffixBadgeVO.stripImg — assignment (line 27)
- makeSuffixBadgeVO.labelDyn — assignment (line 28)
- makeSuffixBadgeVO.labelText — assignment (line 29)
- makeSuffixBadgeVO.activeLabelText — assignment (line 30)

## Imports and inheritance

- badges_vos -> gui.impl (IMPORTS, line 2)
- badges_vos -> gui.impl.gen.resources (IMPORTS, line 3)
- badges_vos -> gui.shared.formatters (IMPORTS, line 4)
- badges_vos -> gui.Scaleform.genConsts.TOOLTIPS_CONSTANTS (IMPORTS, line 5)
- badges_vos -> gui.Scaleform.settings (IMPORTS, line 6)

## Function and method calls

- getSuffixBadgeTooltip -> badge.isSuffixLayout (line 10)
- getSuffixBadgeTooltip -> _UNIQUE_SUFFIX_BADGE_TOOLTIPS.get (line 11)
- getSuffixBadgeTooltip -> badge.getName (line 11)
- makeBadgeVO -> text_styles.stats (line 17)
- makeBadgeVO -> badge.getUserName (line 17)
- makeBadgeVO -> text_styles.main (line 18)
- makeBadgeVO -> badge.getUserDescription (line 18)
- makeBadgeVO -> badge.getHighlightIcon (line 21)
- makeBadgeVO -> badge.isNew (line 22)
- makeBadgeVO -> badge.getBadgeVO (line 23)
- makeSuffixBadgeVO -> R.images.gui.maps.icons.library.badges.strips.c_68x28.dyn (line 27)
- makeSuffixBadgeVO -> format (line 27)
- makeSuffixBadgeVO -> R.strings.badge.suffix.dyn (line 28)
- makeSuffixBadgeVO -> format (line 28)
- makeSuffixBadgeVO -> text_styles.main (line 29)
- makeSuffixBadgeVO -> backport.text (line 29)
- makeSuffixBadgeVO -> labelDyn (line 29)
- makeSuffixBadgeVO -> text_styles.stats (line 30)
- makeSuffixBadgeVO -> backport.text (line 30)
- makeSuffixBadgeVO -> labelDyn (line 30)
- makeSuffixBadgeVO -> text_styles.concatStylesToSingleLine (line 32)
- makeSuffixBadgeVO -> icons.starYellow (line 32)
- makeSuffixBadgeVO -> text_styles.concatStylesToSingleLine (line 33)
- makeSuffixBadgeVO -> icons.starYellow (line 33)
- makeSuffixBadgeVO -> getSuffixBadgeTooltip (line 34)
- makeSuffixBadgeVO -> backport.image (line 35)
- makeSuffixBadgeVO -> stripImg (line 35)
- makeSuffixBadgeVO -> badge.getSuffixSmallIcon (line 36)

## Attribute access

- TOOLTIPS_CONSTANTS.BADGES_SUFFIX_RANKED_ITEM [LOAD] (line 7)
- badge.isSuffixLayout [LOAD] (line 10)
- _UNIQUE_SUFFIX_BADGE_TOOLTIPS.get [LOAD] (line 11)
- badge.getName [LOAD] (line 11)
- TOOLTIPS_CONSTANTS.BADGES_SUFFIX_ITEM [LOAD] (line 11)
- badge.badgeID [LOAD] (line 16)
- text_styles.stats [LOAD] (line 17)
- badge.getUserName [LOAD] (line 17)
- text_styles.main [LOAD] (line 18)
- badge.getUserDescription [LOAD] (line 18)
- badge.isAchieved [LOAD] (line 19)
- badge.isSelected [LOAD] (line 20)
- badge.getHighlightIcon [LOAD] (line 21)
- badge.isNew [LOAD] (line 22)
- badge.getBadgeVO [LOAD] (line 23)
- ICONS_SIZES.X80 [LOAD] (line 23)
- R.images.gui.maps.icons.library.badges.strips.c_68x28.dyn [LOAD] (line 27)
- R.images.gui.maps.icons.library.badges.strips.c_68x28 [LOAD] (line 27)
- R.images.gui.maps.icons.library.badges.strips [LOAD] (line 27)
- R.images.gui.maps.icons.library.badges [LOAD] (line 27)
- R.images.gui.maps.icons.library [LOAD] (line 27)
- R.images.gui.maps.icons [LOAD] (line 27)
- R.images.gui.maps [LOAD] (line 27)
- R.images.gui [LOAD] (line 27)
- R.images [LOAD] (line 27)
- format [LOAD] (line 27)
- badge.badgeID [LOAD] (line 27)
- R.strings.badge.suffix.dyn [LOAD] (line 28)
- R.strings.badge.suffix [LOAD] (line 28)
- R.strings.badge [LOAD] (line 28)
- R.strings [LOAD] (line 28)
- format [LOAD] (line 28)
- badge.badgeID [LOAD] (line 28)
- text_styles.main [LOAD] (line 29)
- backport.text [LOAD] (line 29)
- text_styles.stats [LOAD] (line 30)
- backport.text [LOAD] (line 30)
- badge.badgeID [LOAD] (line 31)
- badge.isTemporary [LOAD] (line 32)
- text_styles.concatStylesToSingleLine [LOAD] (line 32)
- icons.starYellow [LOAD] (line 32)
- badge.isTemporary [LOAD] (line 33)
- text_styles.concatStylesToSingleLine [LOAD] (line 33)
- icons.starYellow [LOAD] (line 33)
- backport.image [LOAD] (line 35)
- badge.getSuffixSmallIcon [LOAD] (line 36)
- badge.isTemporary [LOAD] (line 37)

## Control flow and exception handling

- IF in getSuffixBadgeTooltip (line 10)
- RETURN in getSuffixBadgeTooltip (line 11)
- RETURN in getSuffixBadgeTooltip (line 12)
- RETURN in makeBadgeVO (line 16)
- RETURN in makeSuffixBadgeVO (line 31)

## Name references

- TOOLTIPS_CONSTANTS in badges_vos (line 7)
- badge in getSuffixBadgeTooltip (line 10)
- _UNIQUE_SUFFIX_BADGE_TOOLTIPS in getSuffixBadgeTooltip (line 11)
- badge in getSuffixBadgeTooltip (line 11)
- TOOLTIPS_CONSTANTS in getSuffixBadgeTooltip (line 11)
- badge in makeBadgeVO (line 16)
- text_styles in makeBadgeVO (line 17)
- badge in makeBadgeVO (line 17)
- text_styles in makeBadgeVO (line 18)
- badge in makeBadgeVO (line 18)
- badge in makeBadgeVO (line 19)
- badge in makeBadgeVO (line 20)
- badge in makeBadgeVO (line 21)
- badge in makeBadgeVO (line 22)
- badge in makeBadgeVO (line 23)
- ICONS_SIZES in makeBadgeVO (line 23)
- R in makeSuffixBadgeVO (line 27)
- badge in makeSuffixBadgeVO (line 27)
- R in makeSuffixBadgeVO (line 28)
- badge in makeSuffixBadgeVO (line 28)
- labelDyn in makeSuffixBadgeVO (line 29)
- text_styles in makeSuffixBadgeVO (line 29)
- backport in makeSuffixBadgeVO (line 29)
- labelDyn in makeSuffixBadgeVO (line 29)
- labelDyn in makeSuffixBadgeVO (line 30)
- text_styles in makeSuffixBadgeVO (line 30)
- backport in makeSuffixBadgeVO (line 30)
- labelDyn in makeSuffixBadgeVO (line 30)
- badge in makeSuffixBadgeVO (line 31)
- badge in makeSuffixBadgeVO (line 32)
- text_styles in makeSuffixBadgeVO (line 32)
- labelText in makeSuffixBadgeVO (line 32)
- icons in makeSuffixBadgeVO (line 32)
- labelText in makeSuffixBadgeVO (line 32)
- badge in makeSuffixBadgeVO (line 33)
- text_styles in makeSuffixBadgeVO (line 33)
- activeLabelText in makeSuffixBadgeVO (line 33)
- icons in makeSuffixBadgeVO (line 33)
- activeLabelText in makeSuffixBadgeVO (line 33)
- getSuffixBadgeTooltip in makeSuffixBadgeVO (line 34)
- badge in makeSuffixBadgeVO (line 34)
- stripImg in makeSuffixBadgeVO (line 35)
- backport in makeSuffixBadgeVO (line 35)
- stripImg in makeSuffixBadgeVO (line 35)
- badge in makeSuffixBadgeVO (line 36)
- badge in makeSuffixBadgeVO (line 37)
