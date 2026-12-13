# Static script analysis

- Source: scripts/client/holiday_ops/gui/impl/lobby/gift_machine/ny_gift_machine_bonuses_helper.py
- Source type: loose
- Package: 
- SHA-1: d055b8fb39c4b7ae2a2e51d28bd9ab654427aa1c
- Status: **SOURCE_PARSED**
- Module: ny_gift_machine_bonuses_helper

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _BONUSES_ORDER — assignment (line 11)
- GiftBonusComposer — class (line 33)
  - Bases: PackRentVehiclesAwardComposer
- GiftBonusComposer._packBonus — method (line 35)
  - Arguments: self; bonus; size
  - Defaults: Name(id='EPIC_AWARD_SIZE', ctx=Load())
- GiftBonusComposer._packBonus.packBonus — assignment (line 36)
- getFormattedGiftBonuses — function (line 42)
  - Arguments: rewards; exclude
  - Defaults: Name(id='None', ctx=Load())
- getFormattedGiftBonuses.bonuses — assignment (line 43)
- getFormattedGiftBonuses.maxAwardCount — assignment (line 45)
- getFormattedGiftBonuses.formatter — assignment (line 46)
- getFormattedGiftBonuses.formattedBonuses — assignment (line 47)
- __getGiftBonusesData — function (line 51)
  - Arguments: rewards; exclude
- __getGiftBonusesData.bonuses — assignment (line 53)
- __getGiftBonusesData.exclude — assignment (line 54)
- __bonusesOrderKey — function (line 72)
  - Arguments: bonus
- __bonusesOrderKey.name — assignment (line 73)
- __bonusesOrderKey.key — assignment (line 74)
- __preformatBonuses — function (line 78)
  - Arguments: bonuses

## Imports and inheritance

- ny_gift_machine_bonuses_helper -> __future__ (IMPORTS, line 2)
- ny_gift_machine_bonuses_helper -> future.utils (IMPORTS, line 3)
- ny_gift_machine_bonuses_helper -> constants (IMPORTS, line 4)
- ny_gift_machine_bonuses_helper -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters (IMPORTS, line 5)
- ny_gift_machine_bonuses_helper -> gui.impl.auxiliary.rewards_helper (IMPORTS, line 6)
- ny_gift_machine_bonuses_helper -> gui.server_events.awards_formatters (IMPORTS, line 7)
- ny_gift_machine_bonuses_helper -> gui.server_events.bonuses (IMPORTS, line 8)
- ny_gift_machine_bonuses_helper -> gui.shared.money (IMPORTS, line 9)
- ny_gift_machine_bonuses_helper -> holiday_ops.gui.server_events.awards_formatters (IMPORTS, line 10)
- ny_gift_machine_bonuses_helper.GiftBonusComposer -> PackRentVehiclesAwardComposer (INHERITS, line 33)

## Function and method calls

- GiftBonusComposer._packBonus -> super()._packBonus (line 36)
- GiftBonusComposer._packBonus -> super (line 36)
- getFormattedGiftBonuses -> __getGiftBonusesData (line 43)
- getFormattedGiftBonuses -> __preformatBonuses (line 44)
- getFormattedGiftBonuses -> GiftBonusComposer (line 46)
- getFormattedGiftBonuses -> getHOGiftAwardsPacker (line 46)
- getFormattedGiftBonuses -> formatter.getFormattedBonuses (line 47)
- __getGiftBonusesData -> preparationRewardsCurrency (line 52)
- __getGiftBonusesData -> viewitems (line 55)
- __getGiftBonusesData -> isinstance (line 58)
- __getGiftBonusesData -> getNonQuestBonuses (line 60)
- __getGiftBonusesData -> getNonQuestBonuses (line 63)
- __getGiftBonusesData -> getNonQuestBonuses (line 67)
- __bonusesOrderKey -> bonus.getName (line 73)
- __bonusesOrderKey -> _BONUSES_ORDER.index (line 74)
- __bonusesOrderKey -> len (line 74)
- __preformatBonuses -> bonuses.sort (line 79)

## Attribute access

- Currency.CREDITS [LOAD] (line 11)
- Currency.GOLD [LOAD] (line 12)
- Currency.CRYSTAL [LOAD] (line 13)
- PREMIUM_ENTITLEMENTS.PLUS [LOAD] (line 18)
- CrewBonusTypes.CREW_BOOK_BONUSES [LOAD] (line 29)
- CrewBonusTypes.CREW_SKIN_BONUSES [LOAD] (line 30)
- super()._packBonus [LOAD] (line 36)
- bonus.bonusName [LOAD] (line 37)
- bonus.userName [LOAD] (line 38)
- formatter.getFormattedBonuses [LOAD] (line 47)
- bonus.getName [LOAD] (line 73)
- _BONUSES_ORDER.index [LOAD] (line 74)
- bonuses.sort [LOAD] (line 79)

## Control flow and exception handling

- RETURN in GiftBonusComposer._packBonus (line 39)
- RETURN in getFormattedGiftBonuses (line 48)
- FOR in __getGiftBonusesData (line 55)
- IF in __getGiftBonusesData (line 56)
- IF in __getGiftBonusesData (line 58)
- FOR in __getGiftBonusesData (line 59)
- AUGMENTED_ASSIGNMENT in __getGiftBonusesData (line 60)
- IF in __getGiftBonusesData (line 62)
- AUGMENTED_ASSIGNMENT in __getGiftBonusesData (line 63)
- IF in __getGiftBonusesData (line 64)
- AUGMENTED_ASSIGNMENT in __getGiftBonusesData (line 67)
- RETURN in __getGiftBonusesData (line 69)
- RETURN in __bonusesOrderKey (line 75)

## Name references

- Currency in ny_gift_machine_bonuses_helper (line 11)
- Currency in ny_gift_machine_bonuses_helper (line 12)
- Currency in ny_gift_machine_bonuses_helper (line 13)
- PREMIUM_ENTITLEMENTS in ny_gift_machine_bonuses_helper (line 18)
- CrewBonusTypes in ny_gift_machine_bonuses_helper (line 29)
- CrewBonusTypes in ny_gift_machine_bonuses_helper (line 30)
- super in GiftBonusComposer._packBonus (line 36)
- GiftBonusComposer in GiftBonusComposer._packBonus (line 36)
- self in GiftBonusComposer._packBonus (line 36)
- bonus in GiftBonusComposer._packBonus (line 36)
- size in GiftBonusComposer._packBonus (line 36)
- packBonus in GiftBonusComposer._packBonus (line 37)
- bonus in GiftBonusComposer._packBonus (line 37)
- packBonus in GiftBonusComposer._packBonus (line 38)
- bonus in GiftBonusComposer._packBonus (line 38)
- packBonus in GiftBonusComposer._packBonus (line 39)
- __getGiftBonusesData in getFormattedGiftBonuses (line 43)
- rewards in getFormattedGiftBonuses (line 43)
- exclude in getFormattedGiftBonuses (line 43)
- __preformatBonuses in getFormattedGiftBonuses (line 44)
- bonuses in getFormattedGiftBonuses (line 44)
- GiftBonusComposer in getFormattedGiftBonuses (line 46)
- maxAwardCount in getFormattedGiftBonuses (line 46)
- getHOGiftAwardsPacker in getFormattedGiftBonuses (line 46)
- formatter in getFormattedGiftBonuses (line 47)
- bonuses in getFormattedGiftBonuses (line 47)
- EPIC_AWARD_SIZE in getFormattedGiftBonuses (line 47)
- formattedBonuses in getFormattedGiftBonuses (line 48)
- preparationRewardsCurrency in __getGiftBonusesData (line 52)
- rewards in __getGiftBonusesData (line 52)
- exclude in __getGiftBonusesData (line 54)
- viewitems in __getGiftBonusesData (line 55)
- rewards in __getGiftBonusesData (line 55)
- rewardType in __getGiftBonusesData (line 56)
- exclude in __getGiftBonusesData (line 56)
- rewardType in __getGiftBonusesData (line 58)
- isinstance in __getGiftBonusesData (line 58)
- rewardValue in __getGiftBonusesData (line 58)
- list in __getGiftBonusesData (line 58)
- rewardValue in __getGiftBonusesData (line 59)
- getNonQuestBonuses in __getGiftBonusesData (line 60)
- rewardType in __getGiftBonusesData (line 60)
- vehicleData in __getGiftBonusesData (line 60)
- rewardType in __getGiftBonusesData (line 62)
- getNonQuestBonuses in __getGiftBonusesData (line 63)
- rewardType in __getGiftBonusesData (line 63)
- rewardValue in __getGiftBonusesData (line 63)
- True in __getGiftBonusesData (line 63)
- rewardType in __getGiftBonusesData (line 64)
- rewards in __getGiftBonusesData (line 64)
- getNonQuestBonuses in __getGiftBonusesData (line 67)
- rewardType in __getGiftBonusesData (line 67)
- rewardValue in __getGiftBonusesData (line 67)
- bonuses in __getGiftBonusesData (line 69)
- bonus in __bonusesOrderKey (line 73)
- name in __bonusesOrderKey (line 74)
- _BONUSES_ORDER in __bonusesOrderKey (line 74)
- _BONUSES_ORDER in __bonusesOrderKey (line 74)
- name in __bonusesOrderKey (line 74)
- len in __bonusesOrderKey (line 74)
- _BONUSES_ORDER in __bonusesOrderKey (line 74)
- key in __bonusesOrderKey (line 75)
- bonuses in __preformatBonuses (line 79)
- __bonusesOrderKey in __preformatBonuses (line 79)
