# Static script analysis

- Source: scripts/client/fun_random/gui/battle_results/economics/fun_currency_packers.py
- Source type: loose
- Package: 
- SHA-1: 80b089dc35da1ce208d5b261bf358fe7980d8728
- Status: **SOURCE_PARSED**
- Module: fun_currency_packers

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _STR_PATH — assignment (line 17)
- FunCreditsPacker — class (line 19)
  - Bases: CreditsPacker
- FunCreditsPacker.__slots__ — assignment (line 20)
- FunCreditsPacker.packModel — classmethod (line 22)
  - Arguments: cls; model; currencyType; battleResults
  - Decorators: Name(id='classmethod', ctx=Load())
- FunCreditsPacker.packModel.text — assignment (line 26)
- FunXpPacker — class (line 30)
  - Bases: XpPacker
- FunXpPacker.__slots__ — assignment (line 31)
- FunXpPacker.packModel — classmethod (line 33)
  - Arguments: cls; model; currencyType; battleResults
  - Decorators: Name(id='classmethod', ctx=Load())
- FunXpPacker.packModel.extractor — assignment (line 42)
- FunXpPacker.packModel.label — assignment (line 44)
- FunXpPacker.packModel.label — assignment (line 46)
- FunXpPacker.packModel.label — assignment (line 48)
- FunXpPacker.packModel.text — assignment (line 49)
- FunCrystalsPacker — class (line 54)
  - Bases: CrystalsPacker
- FunCrystalsPacker.__slots__ — assignment (line 55)
- FunCrystalsPacker.packModel — classmethod (line 57)
  - Arguments: cls; model; currencyType; battleResults
  - Decorators: Name(id='classmethod', ctx=Load())
- FunGoldPacker — class (line 63)
  - Bases: CurrencyPacker
- FunGoldPacker._EARNED — assignment (line 64)
- FunGoldPacker.packModel — classmethod (line 66)
  - Arguments: cls; model; currencyType; battleResults
  - Decorators: Name(id='classmethod', ctx=Load())
- FunGoldPacker._getExtractors — classmethod (line 71)
  - Arguments: cls; currencyType; battleResults
  - Decorators: Name(id='classmethod', ctx=Load())

## Imports and inheritance

- fun_currency_packers -> __future__ (IMPORTS, line 2)
- fun_currency_packers -> typing (IMPORTS, line 3)
- fun_currency_packers -> fun_random.gui.battle_results.pbs_helpers (IMPORTS, line 4)
- fun_currency_packers -> gui.battle_results.pbs_helpers.economics (IMPORTS, line 5)
- fun_currency_packers -> gui.battle_results.presenters.packers.economics.crystals_packer (IMPORTS, line 6)
- fun_currency_packers -> gui.battle_results.presenters.packers.economics.credits_packer (IMPORTS, line 7)
- fun_currency_packers -> gui.battle_results.presenters.packers.economics.gold_records (IMPORTS, line 8)
- fun_currency_packers -> gui.battle_results.presenters.packers.economics.xp_packer (IMPORTS, line 9)
- fun_currency_packers -> gui.impl.gen (IMPORTS, line 10)
- fun_currency_packers -> gui.battle_results.settings (IMPORTS, line 11)
- fun_currency_packers -> gui.battle_results.presenters.packers.economics.currency_packers (IMPORTS, line 12)
- fun_currency_packers -> shared_utils (IMPORTS, line 13)
- fun_currency_packers -> gui.battle_results.stats_ctrl (IMPORTS, line 15)
- fun_currency_packers -> fun_random.gui.impl.gen.view_models.views.lobby.tooltips.fun_random_economic_tooltip_view_model (IMPORTS, line 16)
- fun_currency_packers.FunCreditsPacker -> CreditsPacker (INHERITS, line 19)
- fun_currency_packers.FunXpPacker -> XpPacker (INHERITS, line 30)
- fun_currency_packers.FunCrystalsPacker -> CrystalsPacker (INHERITS, line 54)
- fun_currency_packers.FunGoldPacker -> CurrencyPacker (INHERITS, line 63)

## Function and method calls

- FunCreditsPacker.packModel -> super().packModel (line 24)
- FunCreditsPacker.packModel -> super (line 24)
- FunCreditsPacker.packModel -> isPremiumAdvertisingShown (line 25)
- FunCreditsPacker.packModel -> getAdvertising (line 26)
- FunCreditsPacker.packModel -> model.setPremiumAdvertising (line 27)
- FunXpPacker.packModel -> super().packModel (line 35)
- FunXpPacker.packModel -> super (line 35)
- FunXpPacker.packModel -> isPremiumAdvertisingShown (line 36)
- FunXpPacker.packModel -> cls._getExtractors (line 39)
- FunXpPacker.packModel -> first (line 42)
- FunXpPacker.packModel -> len (line 45)
- FunXpPacker.packModel -> getAdvertising (line 49)
- FunXpPacker.packModel -> model.setPremiumAdvertising (line 50)
- FunCrystalsPacker.packModel -> super().packModel (line 59)
- FunCrystalsPacker.packModel -> super (line 59)
- FunCrystalsPacker.packModel -> model.setPremiumAdvertising (line 60)
- FunGoldPacker -> CurrencyGroup (line 64)
- FunGoldPacker.packModel -> super().packModel (line 68)
- FunGoldPacker.packModel -> super (line 68)
- FunGoldPacker.packModel -> model.setPremiumAdvertising (line 69)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 14)
- R.strings.fun_battle_results.economy.double [LOAD] (line 17)
- R.strings.fun_battle_results.economy [LOAD] (line 17)
- R.strings.fun_battle_results [LOAD] (line 17)
- R.strings [LOAD] (line 17)
- super().packModel [LOAD] (line 24)
- _STR_PATH.credits [LOAD] (line 26)
- model.setPremiumAdvertising [LOAD] (line 27)
- super().packModel [LOAD] (line 35)
- cls._getExtractors [LOAD] (line 39)
- CurrenciesConstants.FREE_XP [LOAD] (line 43)
- _STR_PATH.free_xp [LOAD] (line 44)
- CurrenciesConstants.XP_COST [LOAD] (line 45)
- _STR_PATH.xp_and_free_xp [LOAD] (line 46)
- _STR_PATH.xp [LOAD] (line 48)
- model.setPremiumAdvertising [LOAD] (line 50)
- super().packModel [LOAD] (line 59)
- model.setPremiumAdvertising [LOAD] (line 60)
- super().packModel [LOAD] (line 68)
- model.setPremiumAdvertising [LOAD] (line 69)

## Control flow and exception handling

- IF in fun_currency_packers (line 14)
- IF in FunCreditsPacker.packModel (line 25)
- IF in FunXpPacker.packModel (line 36)
- RETURN in FunXpPacker.packModel (line 37)
- IF in FunXpPacker.packModel (line 40)
- RETURN in FunXpPacker.packModel (line 41)
- IF in FunXpPacker.packModel (line 43)
- IF in FunXpPacker.packModel (line 45)
- RETURN in FunXpPacker.packModel (line 51)
- RETURN in FunGoldPacker._getExtractors (line 73)

## Name references

- typing in fun_currency_packers (line 14)
- R in fun_currency_packers (line 17)
- super in FunCreditsPacker.packModel (line 24)
- FunCreditsPacker in FunCreditsPacker.packModel (line 24)
- cls in FunCreditsPacker.packModel (line 24)
- model in FunCreditsPacker.packModel (line 24)
- currencyType in FunCreditsPacker.packModel (line 24)
- battleResults in FunCreditsPacker.packModel (line 24)
- isPremiumAdvertisingShown in FunCreditsPacker.packModel (line 25)
- currencyType in FunCreditsPacker.packModel (line 25)
- battleResults in FunCreditsPacker.packModel (line 25)
- getAdvertising in FunCreditsPacker.packModel (line 26)
- getDirectMoneyRecords in FunCreditsPacker.packModel (line 26)
- _STR_PATH in FunCreditsPacker.packModel (line 26)
- battleResults in FunCreditsPacker.packModel (line 26)
- model in FunCreditsPacker.packModel (line 27)
- text in FunCreditsPacker.packModel (line 27)
- super in FunXpPacker.packModel (line 35)
- FunXpPacker in FunXpPacker.packModel (line 35)
- cls in FunXpPacker.packModel (line 35)
- model in FunXpPacker.packModel (line 35)
- currencyType in FunXpPacker.packModel (line 35)
- battleResults in FunXpPacker.packModel (line 35)
- isPremiumAdvertisingShown in FunXpPacker.packModel (line 36)
- currencyType in FunXpPacker.packModel (line 36)
- battleResults in FunXpPacker.packModel (line 36)
- cls in FunXpPacker.packModel (line 39)
- currencyType in FunXpPacker.packModel (line 39)
- battleResults in FunXpPacker.packModel (line 39)
- extractors in FunXpPacker.packModel (line 40)
- None in FunXpPacker.packModel (line 40)
- first in FunXpPacker.packModel (line 42)
- extractors in FunXpPacker.packModel (line 42)
- currencyType in FunXpPacker.packModel (line 43)
- CurrenciesConstants in FunXpPacker.packModel (line 43)
- _STR_PATH in FunXpPacker.packModel (line 44)
- currencyType in FunXpPacker.packModel (line 45)
- CurrenciesConstants in FunXpPacker.packModel (line 45)
- len in FunXpPacker.packModel (line 45)
- extractors in FunXpPacker.packModel (line 45)
- _STR_PATH in FunXpPacker.packModel (line 46)
- _STR_PATH in FunXpPacker.packModel (line 48)
- getAdvertising in FunXpPacker.packModel (line 49)
- extractor in FunXpPacker.packModel (line 49)
- label in FunXpPacker.packModel (line 49)
- battleResults in FunXpPacker.packModel (line 49)
- model in FunXpPacker.packModel (line 50)
- text in FunXpPacker.packModel (line 50)
- super in FunCrystalsPacker.packModel (line 59)
- FunCrystalsPacker in FunCrystalsPacker.packModel (line 59)
- cls in FunCrystalsPacker.packModel (line 59)
- model in FunCrystalsPacker.packModel (line 59)
- currencyType in FunCrystalsPacker.packModel (line 59)
- battleResults in FunCrystalsPacker.packModel (line 59)
- model in FunCrystalsPacker.packModel (line 60)
- CurrencyGroup in FunGoldPacker (line 64)
- None in FunGoldPacker (line 64)
- GOLD_EVENT_PAYMENTS in FunGoldPacker (line 64)
- super in FunGoldPacker.packModel (line 68)
- FunGoldPacker in FunGoldPacker.packModel (line 68)
- cls in FunGoldPacker.packModel (line 68)
- model in FunGoldPacker.packModel (line 68)
- currencyType in FunGoldPacker.packModel (line 68)
- battleResults in FunGoldPacker.packModel (line 68)
- model in FunGoldPacker.packModel (line 69)
- getDirectMoneyRecords in FunGoldPacker._getExtractors (line 73)
- zip in FunGoldPacker._getExtractors (line 73)
