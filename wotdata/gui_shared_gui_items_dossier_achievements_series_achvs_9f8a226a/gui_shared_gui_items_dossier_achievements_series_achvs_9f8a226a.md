# gui.shared.gui_items.dossier.achievements.series_achvs runtime API

- Module: gui.shared.gui_items.dossier.achievements.series_achvs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:21Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.achievements.series_achvs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AimerAchievement", 
    "ArmorPiercerAchievement", 
    "DeathTrackAchievement", 
    "Deprecated", 
    "DiehardAchievement", 
    "EFC2016Achievement", 
    "HandOfDeathAchievement", 
    "InvincibleAchievement", 
    "NoProgressBar", 
    "Quest", 
    "RankedBattlesHeroAchievement", 
    "SeriesAchievement", 
    "TacticalBreakthroughAchievement", 
    "TitleSniperAchievement", 
    "VictoryMarchAchievement", 
    "VictoryMarchClubAchievement", 
    "WFC2014Achievement", 
    "_AB", 
    "absolute_import"
  ]
}

### gui.shared.gui_items.dossier.achievements.series_achvs.AimerAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getCounterRecordNames"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar", 
    "gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.series_achvs.AimerAchievement._getCounterRecordNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.AimerAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/series_achvs.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs.ArmorPiercerAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getCounterRecordNames"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.series_achvs.ArmorPiercerAchievement._getCounterRecordNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.ArmorPiercerAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/series_achvs.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs.DeathTrackAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getCounterRecordNames"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar", 
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.Quest", 
    "gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.series_achvs.DeathTrackAchievement._getCounterRecordNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.DeathTrackAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/series_achvs.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs.Deprecated

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "checkIsValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.series_achvs.Deprecated.checkIsValid

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.Deprecated", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "block", 
      "name", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/Deprecated.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs.DiehardAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getCounterRecordNames"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.series_achvs.DiehardAchievement._getCounterRecordNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.DiehardAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/series_achvs.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs.EFC2016Achievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getCounterRecordNames"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.Quest", 
    "gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.series_achvs.EFC2016Achievement._getCounterRecordNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.EFC2016Achievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/series_achvs.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs.HandOfDeathAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getCounterRecordNames"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.series_achvs.HandOfDeathAchievement._getCounterRecordNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.HandOfDeathAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/series_achvs.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs.InvincibleAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getCounterRecordNames"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.series_achvs.InvincibleAchievement._getCounterRecordNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.InvincibleAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/series_achvs.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs.NoProgressBar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_readLevelUpTotalValue", 
    "_readLevelUpValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.series_achvs.NoProgressBar._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.NoProgressBar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/NoProgressBar.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs.NoProgressBar._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.NoProgressBar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/NoProgressBar.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs.Quest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "checkIsValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.series_achvs.Quest.checkIsValid

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.Quest", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "block", 
      "name", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/Quest.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs.RankedBattlesHeroAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getCounterRecordNames"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.Quest", 
    "gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.series_achvs.RankedBattlesHeroAchievement._getCounterRecordNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.RankedBattlesHeroAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/series_achvs.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getCounterRecordNames", 
    "_readLevelUpTotalValue", 
    "_readLevelUpValue", 
    "_readValue", 
    "getI18nValue", 
    "getMaxSeriesInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement._getCounterRecordNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/series.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/series.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/series.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement._readValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/series.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement.getI18nValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/series.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement.getMaxSeriesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/series.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs.TacticalBreakthroughAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getCounterRecordNames"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.series_achvs.TacticalBreakthroughAchievement._getCounterRecordNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.TacticalBreakthroughAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/series_achvs.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs.TitleSniperAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getCounterRecordNames"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.series_achvs.TitleSniperAchievement._getCounterRecordNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.TitleSniperAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/series_achvs.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs.VictoryMarchAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getCounterRecordNames"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated", 
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar", 
    "gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.series_achvs.VictoryMarchAchievement._getCounterRecordNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.VictoryMarchAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/series_achvs.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs.VictoryMarchClubAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getCounterRecordNames"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated", 
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar", 
    "gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.series_achvs.VictoryMarchClubAchievement._getCounterRecordNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.VictoryMarchClubAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/series_achvs.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs.WFC2014Achievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getCounterRecordNames"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.Quest", 
    "gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.series_achvs.WFC2014Achievement._getCounterRecordNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.series_achvs.WFC2014Achievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/series_achvs.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.series_achvs._AB

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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

- gui.shared.gui_items.dossier.achievements.series_achvs.AimerAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.AimerAchievement._getCounterRecordNames (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.AimerAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.AimerAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.ArmorPiercerAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.ArmorPiercerAchievement._getCounterRecordNames (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.ArmorPiercerAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.DeathTrackAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.DeathTrackAchievement._getCounterRecordNames (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.DeathTrackAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.DeathTrackAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.Quest (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.DeathTrackAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.Deprecated — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.Deprecated.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.Deprecated — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.DiehardAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.DiehardAchievement._getCounterRecordNames (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.DiehardAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.EFC2016Achievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.EFC2016Achievement._getCounterRecordNames (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.EFC2016Achievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.Quest (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.EFC2016Achievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.HandOfDeathAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.HandOfDeathAchievement._getCounterRecordNames (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.HandOfDeathAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.InvincibleAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.InvincibleAchievement._getCounterRecordNames (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.InvincibleAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.NoProgressBar — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.NoProgressBar._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.NoProgressBar — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.NoProgressBar._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.NoProgressBar — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.Quest — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.Quest.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.Quest — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.RankedBattlesHeroAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.RankedBattlesHeroAchievement._getCounterRecordNames (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.RankedBattlesHeroAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.Quest (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.RankedBattlesHeroAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement._getCounterRecordNames (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement.getI18nValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement.getMaxSeriesInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.SeriesAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.TacticalBreakthroughAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.TacticalBreakthroughAchievement._getCounterRecordNames (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.TacticalBreakthroughAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.TitleSniperAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.TitleSniperAchievement._getCounterRecordNames (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.TitleSniperAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.VictoryMarchAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.VictoryMarchAchievement._getCounterRecordNames (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.VictoryMarchAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.VictoryMarchAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.VictoryMarchAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.VictoryMarchClubAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.VictoryMarchClubAchievement._getCounterRecordNames (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.VictoryMarchClubAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.VictoryMarchClubAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.VictoryMarchClubAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.WFC2014Achievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.series_achvs.WFC2014Achievement._getCounterRecordNames (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.series_achvs.WFC2014Achievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.Quest (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.series_achvs.WFC2014Achievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.series.SeriesAchievement (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:45:21Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 50 relationships.
