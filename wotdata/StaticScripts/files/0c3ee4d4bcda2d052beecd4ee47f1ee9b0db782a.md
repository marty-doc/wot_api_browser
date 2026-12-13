# Static script analysis

- Source: scripts/client/grinch/gui/prebattle_hints/random_prb_hints.pyc
- Source type: loose
- Package: 
- SHA-1: b1c2061668f1a0a6c872220090863fa87a8e0416
- Status: **BYTECODE_DECOMPILED**
- Module: random_prb_hints

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _createHtmlTextWithDescr — function (line 8)
  - Arguments: title; descrTxt
- _makeImgPath — function (line 13)
  - Arguments: index
- GrinchPrbRandomHintManager — class (line 17)
  - Bases: object
- GrinchPrbRandomHintManager.__init__ — method (line 19)
  - Arguments: self
- GrinchPrbRandomHintManager._fillPrbHintTexts — method (line 28)
  - Arguments: self
- GrinchPrbRandomHintManager._fillPrbHintTexts.prbHintsTexts — assignment (line 29)
- GrinchPrbRandomHintManager._fillPrbImgs — method (line 35)
  - Arguments: self
- GrinchPrbRandomHintManager._fillPrbImgs.prbHintsImgs — assignment (line 36)
- GrinchPrbRandomHintManager.incrementIndexes — method (line 42)
  - Arguments: self
- GrinchPrbRandomHintManager.getHintText — method (line 46)
  - Arguments: self
- GrinchPrbRandomHintManager.getHintImagePath — method (line 49)
  - Arguments: self

## Imports and inheritance

- random_prb_hints -> __future__ (IMPORTS, line 2)
- random_prb_hints -> random (IMPORTS, line 3)
- random_prb_hints -> gui (IMPORTS, line 4)
- random_prb_hints -> gui.impl (IMPORTS, line 5)
- random_prb_hints -> gui.impl.gen (IMPORTS, line 6)
- random_prb_hints.GrinchPrbRandomHintManager -> object (INHERITS, line 17)

## Function and method calls

- _createHtmlTextWithDescr -> makeHtmlString (line 9)
- _createHtmlTextWithDescr -> backport.text (line 9)
- _createHtmlTextWithDescr -> backport.text (line 10)
- _makeImgPath -> format (line 14)
- GrinchPrbRandomHintManager.__init__ -> super().__init__ (line 20)
- GrinchPrbRandomHintManager.__init__ -> super (line 20)
- GrinchPrbRandomHintManager.__init__ -> self._fillPrbHintTexts (line 25)
- GrinchPrbRandomHintManager.__init__ -> self._fillPrbImgs (line 26)
- GrinchPrbRandomHintManager._fillPrbHintTexts -> prbHintsTexts.values (line 30)
- GrinchPrbRandomHintManager._fillPrbHintTexts -> self._texts.append (line 31)
- GrinchPrbRandomHintManager._fillPrbHintTexts -> _createHtmlTextWithDescr (line 31)
- GrinchPrbRandomHintManager._fillPrbHintTexts -> txtItem.title (line 31)
- GrinchPrbRandomHintManager._fillPrbHintTexts -> txtItem.description (line 31)
- GrinchPrbRandomHintManager._fillPrbHintTexts -> random.shuffle (line 33)
- GrinchPrbRandomHintManager._fillPrbImgs -> prbHintsImgs.keys (line 37)
- GrinchPrbRandomHintManager._fillPrbImgs -> self._imgs.append (line 38)
- GrinchPrbRandomHintManager._fillPrbImgs -> _makeImgPath (line 38)
- GrinchPrbRandomHintManager._fillPrbImgs -> random.shuffle (line 40)
- GrinchPrbRandomHintManager.incrementIndexes -> len (line 43)
- GrinchPrbRandomHintManager.incrementIndexes -> len (line 44)

## Attribute access

- backport.text [LOAD] (line 9)
- backport.text [LOAD] (line 10)
- format [LOAD] (line 14)
- super().__init__ [LOAD] (line 20)
- self._imgs [STORE] (line 21)
- self._texts [STORE] (line 22)
- self._currentImgIndex [STORE] (line 23)
- self._currentHintTextIndex [STORE] (line 24)
- self._fillPrbHintTexts [LOAD] (line 25)
- self._fillPrbImgs [LOAD] (line 26)
- R.strings.grinch.battle.loadingScreen [LOAD] (line 29)
- R.strings.grinch.battle [LOAD] (line 29)
- R.strings.grinch [LOAD] (line 29)
- R.strings [LOAD] (line 29)
- prbHintsTexts.values [LOAD] (line 30)
- self._texts.append [LOAD] (line 31)
- self._texts [LOAD] (line 31)
- txtItem.title [LOAD] (line 31)
- txtItem.description [LOAD] (line 31)
- random.shuffle [LOAD] (line 33)
- self._texts [LOAD] (line 33)
- R.images.grinch.gui.maps.icons.map.screen.prebattle_hints [LOAD] (line 36)
- R.images.grinch.gui.maps.icons.map.screen [LOAD] (line 36)
- R.images.grinch.gui.maps.icons.map [LOAD] (line 36)
- R.images.grinch.gui.maps.icons [LOAD] (line 36)
- R.images.grinch.gui.maps [LOAD] (line 36)
- R.images.grinch.gui [LOAD] (line 36)
- R.images.grinch [LOAD] (line 36)
- R.images [LOAD] (line 36)
- prbHintsImgs.keys [LOAD] (line 37)
- self._imgs.append [LOAD] (line 38)
- self._imgs [LOAD] (line 38)
- random.shuffle [LOAD] (line 40)
- self._imgs [LOAD] (line 40)
- self._currentHintTextIndex [STORE] (line 43)
- self._currentHintTextIndex [LOAD] (line 43)
- self._texts [LOAD] (line 43)
- self._currentImgIndex [STORE] (line 44)
- self._currentImgIndex [LOAD] (line 44)
- self._imgs [LOAD] (line 44)
- self._texts [LOAD] (line 47)
- self._currentHintTextIndex [LOAD] (line 47)
- self._imgs [LOAD] (line 50)
- self._currentImgIndex [LOAD] (line 50)

## Control flow and exception handling

- RETURN in _createHtmlTextWithDescr (line 9)
- RETURN in _makeImgPath (line 14)
- ATTRIBUTE_ASSIGNMENT in GrinchPrbRandomHintManager.__init__ (line 21)
- ATTRIBUTE_ASSIGNMENT in GrinchPrbRandomHintManager.__init__ (line 22)
- ATTRIBUTE_ASSIGNMENT in GrinchPrbRandomHintManager.__init__ (line 23)
- ATTRIBUTE_ASSIGNMENT in GrinchPrbRandomHintManager.__init__ (line 24)
- FOR in GrinchPrbRandomHintManager._fillPrbHintTexts (line 30)
- FOR in GrinchPrbRandomHintManager._fillPrbImgs (line 37)
- ATTRIBUTE_ASSIGNMENT in GrinchPrbRandomHintManager.incrementIndexes (line 43)
- ATTRIBUTE_ASSIGNMENT in GrinchPrbRandomHintManager.incrementIndexes (line 44)
- RETURN in GrinchPrbRandomHintManager.getHintText (line 47)
- RETURN in GrinchPrbRandomHintManager.getHintImagePath (line 50)

## Name references

- makeHtmlString in _createHtmlTextWithDescr (line 9)
- backport in _createHtmlTextWithDescr (line 9)
- title in _createHtmlTextWithDescr (line 9)
- backport in _createHtmlTextWithDescr (line 10)
- descrTxt in _createHtmlTextWithDescr (line 10)
- index in _makeImgPath (line 14)
- super in GrinchPrbRandomHintManager.__init__ (line 20)
- GrinchPrbRandomHintManager in GrinchPrbRandomHintManager.__init__ (line 20)
- self in GrinchPrbRandomHintManager.__init__ (line 20)
- self in GrinchPrbRandomHintManager.__init__ (line 21)
- self in GrinchPrbRandomHintManager.__init__ (line 22)
- self in GrinchPrbRandomHintManager.__init__ (line 23)
- self in GrinchPrbRandomHintManager.__init__ (line 24)
- self in GrinchPrbRandomHintManager.__init__ (line 25)
- self in GrinchPrbRandomHintManager.__init__ (line 26)
- R in GrinchPrbRandomHintManager._fillPrbHintTexts (line 29)
- prbHintsTexts in GrinchPrbRandomHintManager._fillPrbHintTexts (line 30)
- self in GrinchPrbRandomHintManager._fillPrbHintTexts (line 31)
- _createHtmlTextWithDescr in GrinchPrbRandomHintManager._fillPrbHintTexts (line 31)
- txtItem in GrinchPrbRandomHintManager._fillPrbHintTexts (line 31)
- txtItem in GrinchPrbRandomHintManager._fillPrbHintTexts (line 31)
- random in GrinchPrbRandomHintManager._fillPrbHintTexts (line 33)
- self in GrinchPrbRandomHintManager._fillPrbHintTexts (line 33)
- R in GrinchPrbRandomHintManager._fillPrbImgs (line 36)
- prbHintsImgs in GrinchPrbRandomHintManager._fillPrbImgs (line 37)
- self in GrinchPrbRandomHintManager._fillPrbImgs (line 38)
- _makeImgPath in GrinchPrbRandomHintManager._fillPrbImgs (line 38)
- imgName in GrinchPrbRandomHintManager._fillPrbImgs (line 38)
- random in GrinchPrbRandomHintManager._fillPrbImgs (line 40)
- self in GrinchPrbRandomHintManager._fillPrbImgs (line 40)
- self in GrinchPrbRandomHintManager.incrementIndexes (line 43)
- self in GrinchPrbRandomHintManager.incrementIndexes (line 43)
- len in GrinchPrbRandomHintManager.incrementIndexes (line 43)
- self in GrinchPrbRandomHintManager.incrementIndexes (line 43)
- self in GrinchPrbRandomHintManager.incrementIndexes (line 44)
- self in GrinchPrbRandomHintManager.incrementIndexes (line 44)
- len in GrinchPrbRandomHintManager.incrementIndexes (line 44)
- self in GrinchPrbRandomHintManager.incrementIndexes (line 44)
- self in GrinchPrbRandomHintManager.getHintText (line 47)
- self in GrinchPrbRandomHintManager.getHintText (line 47)
- self in GrinchPrbRandomHintManager.getHintImagePath (line 50)
- self in GrinchPrbRandomHintManager.getHintImagePath (line 50)
