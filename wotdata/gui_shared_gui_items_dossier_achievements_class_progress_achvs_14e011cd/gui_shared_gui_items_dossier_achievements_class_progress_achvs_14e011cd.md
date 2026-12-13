# gui.shared.gui_items.dossier.achievements.class_progress_achvs runtime API

- Module: gui.shared.gui_items.dossier.achievements.class_progress_achvs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:08Z
- Symbols: 110
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.achievements.class_progress_achvs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BattleTestedAchievement", 
    "ClassProgressAchievement", 
    "Deprecated", 
    "ForTacticalOperationsAchievement", 
    "Fortification", 
    "GuardsmanAchievement", 
    "MakerOfHistoryAchievement", 
    "MarkI100Years", 
    "MedalAbramsAchievement", 
    "MedalCariusAchievement", 
    "MedalEkinsAchievement", 
    "MedalKayAchievement", 
    "MedalKnispelAchievement", 
    "MedalLavrinenkoAchievement", 
    "MedalLeClercAchievement", 
    "MedalPoppelAchievement", 
    "MedalRotmistrovAchievement", 
    "NoProgressBar", 
    "RankedDivisionFighterAchievement", 
    "RankedStayingPowerAchievement", 
    "ReferralProgramClassAchievement", 
    "SoldierOfFortuneAchievement", 
    "StormLordAchievement", 
    "StrategicOperationsAchievement", 
    "WinnerLaurelsAchievement", 
    "_AB", 
    "absolute_import", 
    "validators"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "MIN_LVL", 
    "NO_LVL", 
    "_currentProgressValue", 
    "_getUserNameCtx", 
    "_readCurrentProgressValue", 
    "_readLevelUpTotalValue", 
    "_readLevelUpValue", 
    "getI18nValue", 
    "getIconName", 
    "getNotificationInfo", 
    "getProgressValue", 
    "getUserName", 
    "getValue", 
    "isInNear"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement._getUserNameCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getI18nValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getNotificationInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getProgressValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.isInNear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.Deprecated

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "checkIsValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.Deprecated.checkIsValid

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.Deprecated"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.Fortification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "checkIsValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.Fortification.checkIsValid

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.Fortification"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated", 
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar", 
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated", 
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar", 
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MarkI100Years

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "checkIsValid"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MarkI100Years.checkIsValid

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MarkI100Years"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.NoProgressBar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_readLevelUpTotalValue", 
    "_readLevelUpValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.NoProgressBar._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.NoProgressBar"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.NoProgressBar._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.NoProgressBar"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_RankedDivisionFighterAchievement__ACHIEVEMENT_COUNTER", 
    "_RankedDivisionFighterAchievement__ACHIEVEMENT_NAME", 
    "_RankedDivisionFighterAchievement__DEFAULT_LEVEL", 
    "_RankedDivisionFighterAchievement__getLvlValue", 
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "_readValue", 
    "checkIsInDossier", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement._RankedDivisionFighterAchievement__getLvlValue

- Kind: method
- Signature: (cls, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement._readValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement.checkIsInDossier

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_RankedStayingPowerAchievement__ACHIEVEMENT_COUNTER", 
    "_RankedStayingPowerAchievement__ACHIEVEMENT_NAME", 
    "_RankedStayingPowerAchievement__DEFAULT_LEVEL", 
    "_RankedStayingPowerAchievement__getLvlValue", 
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "_readValue", 
    "checkIsInDossier", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement._RankedStayingPowerAchievement__getLvlValue

- Kind: method
- Signature: (cls, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement._readValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement.checkIsInDossier

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "checkIsValid", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement.checkIsValid

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification.Fortification", 
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated", 
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar", 
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated", 
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar", 
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated", 
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar", 
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement"
}

### gui.shared.gui_items.dossier.achievements.class_progress_achvs._AB

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "CLIENT", 
    "EPIC_BATTLE", 
    "FALLOUT", 
    "FORT", 
    "HISTORICAL", 
    "RARE", 
    "RATED_7X7", 
    "SINGLE", 
    "SINGLE_7X7", 
    "STEAM", 
    "TEAM_7X7", 
    "TOTAL", 
    "UNIQUE"
  ], 
  "bases": []
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement._getUserNameCtx (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getI18nValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getIconName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getNotificationInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getUserName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.isInNear (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.Deprecated — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.Deprecated.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.Deprecated — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.Fortification — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.Fortification.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.Fortification — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MarkI100Years — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MarkI100Years.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MarkI100Years — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.NoProgressBar — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.NoProgressBar._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.NoProgressBar — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.NoProgressBar._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.NoProgressBar — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement._RankedDivisionFighterAchievement__getLvlValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement.checkIsInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement._RankedStayingPowerAchievement__getLvlValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement.checkIsInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification.Fortification (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs — IMPORTS → gui.shared.gui_items.dossier.achievements.validators (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:08Z | runtime_introspection | Read-only REPL inventory: 110 symbols and 120 relationships.
