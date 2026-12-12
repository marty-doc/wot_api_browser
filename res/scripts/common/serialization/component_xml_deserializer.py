# Embedded file name: scripts/common/serialization/component_xml_deserializer.py
from __future__ import absolute_import
from typing import Tuple, Any
from future.utils import iteritems
import ResMgr
from constants import IS_EDITOR
from items import decodeEnum
from items.components.c11n_constants import ApplyArea, Options
from items.utils import getEditorOnlySection
from serialization.definitions import FieldFlags, FieldTypes
from serialization.exceptions import SerializationException
from serialization.serializable_component import SerializableComponent
__all__ = ('ComponentXmlDeserializer',)

class ComponentXmlDeserializer(object):
    __slots__ = ('customTypes',)

    def __init__(self, customTypes):
        self.customTypes = customTypes
        super(ComponentXmlDeserializer, self).__init__()

    def decode(self, itemType, xmlCtx, section):
        obj = self.__decodeCustomType(itemType, xmlCtx, section)
        return obj

    def __decodeCustomType--- This code section failed: ---

0	LOAD_FAST         'self'
3	LOAD_ATTR         'customTypes'
6	LOAD_FAST         'customType'
9	BINARY_SUBSCR     None
10	STORE_FAST        'cls'

13	LOAD_FAST         'cls'
16	CALL_FUNCTION_0   None
19	STORE_FAST        'instance'

22	SETUP_LOOP        '644'
25	LOAD_GLOBAL       'iteritems'
28	LOAD_FAST         'cls'
31	LOAD_ATTR         'fields'
34	CALL_FUNCTION_1   None
37	GET_ITER          None
38	FOR_ITER          '643'
41	UNPACK_SEQUENCE_2 None
44	STORE_FAST        'fname'
47	STORE_FAST        'finfo'

50	LOAD_FAST         'finfo'
53	LOAD_ATTR         'flags'
56	LOAD_GLOBAL       'FieldFlags'
59	LOAD_ATTR         'NON_XML'
62	BINARY_AND        None
63	POP_JUMP_IF_FALSE '72'

66	CONTINUE          '38'
69	JUMP_FORWARD      '72'
72_0	COME_FROM         '69'

72	LOAD_FAST         'section'
75	LOAD_ATTR         'has_key'
78	LOAD_FAST         'fname'
81	CALL_FUNCTION_1   None
84	POP_JUMP_IF_TRUE  '175'

87	LOAD_GLOBAL       'IS_EDITOR'
90	POP_JUMP_IF_FALSE '38'
93	LOAD_FAST         'finfo'
96	LOAD_ATTR         'flags'
99	LOAD_GLOBAL       'FieldFlags'
102	LOAD_ATTR         'SAVE_AS_EDITOR_ONLY'
105	BINARY_AND        None
106_0	COME_FROM         '90'
106	POP_JUMP_IF_FALSE '38'

109	LOAD_GLOBAL       'getEditorOnlySection'
112	LOAD_FAST         'section'
115	CALL_FUNCTION_1   None
118	STORE_FAST        'editorOnlySection'

121	LOAD_FAST         'editorOnlySection'
124	LOAD_CONST        None
127	COMPARE_OP        'is not'
130	POP_JUMP_IF_FALSE '38'

133	LOAD_FAST         'editorOnlySection'
136	LOAD_ATTR         'has_key'
139	LOAD_FAST         'fname'
142	CALL_FUNCTION_1   None
145_0	COME_FROM         '130'
145	POP_JUMP_IF_FALSE '38'

148	LOAD_FAST         'editorOnlySection'
151	STORE_FAST        'section'
154	JUMP_ABSOLUTE     '166'

157	CONTINUE          '38'
160	JUMP_ABSOLUTE     '172'

163	CONTINUE          '38'
166	JUMP_ABSOLUTE     '175'

169	CONTINUE          '38'
172	JUMP_FORWARD      '175'
175_0	COME_FROM         '172'

175	LOAD_FAST         'finfo'
178	LOAD_ATTR         'type'
181	STORE_FAST        'ftype'

184	LOAD_FAST         'ftype'
187	LOAD_GLOBAL       'FieldTypes'
190	LOAD_ATTR         'VARINT'
193	COMPARE_OP        '=='
196	POP_JUMP_IF_FALSE '217'

199	LOAD_FAST         'section'
202	LOAD_ATTR         'readInt'
205	LOAD_FAST         'fname'
208	CALL_FUNCTION_1   None
211	STORE_FAST        'value'
214	JUMP_FORWARD      '552'

217	LOAD_FAST         'ftype'
220	LOAD_GLOBAL       'FieldTypes'
223	LOAD_ATTR         'FLOAT'
226	COMPARE_OP        '=='
229	POP_JUMP_IF_FALSE '250'

232	LOAD_FAST         'section'
235	LOAD_ATTR         'readFloat'
238	LOAD_FAST         'fname'
241	CALL_FUNCTION_1   None
244	STORE_FAST        'value'
247	JUMP_FORWARD      '552'

250	LOAD_FAST         'ftype'
253	LOAD_GLOBAL       'FieldTypes'
256	LOAD_ATTR         'APPLY_AREA_ENUM'
259	COMPARE_OP        '=='
262	POP_JUMP_IF_FALSE '295'

265	LOAD_FAST         'self'
268	LOAD_ATTR         '__decodeEnum'
271	LOAD_FAST         'section'
274	LOAD_ATTR         'readString'
277	LOAD_FAST         'fname'
280	CALL_FUNCTION_1   None
283	LOAD_GLOBAL       'ApplyArea'
286	CALL_FUNCTION_2   None
289	STORE_FAST        'value'
292	JUMP_FORWARD      '552'

295	LOAD_FAST         'ftype'
298	LOAD_GLOBAL       'FieldTypes'
301	LOAD_ATTR         'TAGS'
304	COMPARE_OP        '=='
307	POP_JUMP_IF_FALSE '340'

310	LOAD_GLOBAL       'tuple'
313	LOAD_FAST         'section'
316	LOAD_ATTR         'readString'
319	LOAD_FAST         'fname'
322	CALL_FUNCTION_1   None
325	LOAD_ATTR         'split'
328	CALL_FUNCTION_0   None
331	CALL_FUNCTION_1   None
334	STORE_FAST        'value'
337	JUMP_FORWARD      '552'

340	LOAD_FAST         'ftype'
343	LOAD_GLOBAL       'FieldTypes'
346	LOAD_ATTR         'STRING'
349	COMPARE_OP        '=='
352	POP_JUMP_IF_FALSE '373'

355	LOAD_FAST         'section'
358	LOAD_ATTR         'readString'
361	LOAD_FAST         'fname'
364	CALL_FUNCTION_1   None
367	STORE_FAST        'value'
370	JUMP_FORWARD      '552'

373	LOAD_FAST         'ftype'
376	LOAD_GLOBAL       'FieldTypes'
379	LOAD_ATTR         'OPTIONS_ENUM'
382	COMPARE_OP        '=='
385	POP_JUMP_IF_FALSE '418'

388	LOAD_FAST         'self'
391	LOAD_ATTR         '__decodeEnum'
394	LOAD_FAST         'section'
397	LOAD_ATTR         'readString'
400	LOAD_FAST         'fname'
403	CALL_FUNCTION_1   None
406	LOAD_GLOBAL       'Options'
409	CALL_FUNCTION_2   None
412	STORE_FAST        'value'
415	JUMP_FORWARD      '552'

418	LOAD_FAST         'ftype'
421	LOAD_GLOBAL       'FieldTypes'
424	LOAD_ATTR         'TYPED_ARRAY'
427	BINARY_AND        None
428	POP_JUMP_IF_FALSE '478'

431	LOAD_FAST         'ftype'
434	LOAD_GLOBAL       'FieldTypes'
437	LOAD_ATTR         'TYPED_ARRAY'
440	BINARY_XOR        None
441	STORE_FAST        'itemType'

444	LOAD_FAST         'self'
447	LOAD_ATTR         '__decodeArray'
450	LOAD_FAST         'itemType'
453	LOAD_FAST         'ctx'
456	LOAD_FAST         'fname'
459	BUILD_TUPLE_2     None
462	LOAD_FAST         'section'
465	LOAD_FAST         'fname'
468	BINARY_SUBSCR     None
469	CALL_FUNCTION_3   None
472	STORE_FAST        'value'
475	JUMP_FORWARD      '552'

478	LOAD_FAST         'ftype'
481	LOAD_GLOBAL       'FieldTypes'
484	LOAD_ATTR         'CUSTOM_TYPE_OFFSET'
487	COMPARE_OP        '>='
490	POP_JUMP_IF_FALSE '540'

493	LOAD_FAST         'ftype'
496	LOAD_GLOBAL       'FieldTypes'
499	LOAD_ATTR         'CUSTOM_TYPE_OFFSET'
502	BINARY_FLOOR_DIVIDE None
503	STORE_FAST        'ftype'

506	LOAD_FAST         'self'
509	LOAD_ATTR         '__decodeCustomType'
512	LOAD_FAST         'ftype'
515	LOAD_FAST         'ctx'
518	LOAD_FAST         'fname'
521	BUILD_TUPLE_2     None
524	LOAD_FAST         'section'
527	LOAD_FAST         'fname'
530	BINARY_SUBSCR     None
531	CALL_FUNCTION_3   None
534	STORE_FAST        'value'
537	JUMP_FORWARD      '552'

540	LOAD_GLOBAL       'SerializationException'
543	LOAD_CONST        'Unsupported item type'
546	CALL_FUNCTION_1   None
549	RAISE_VARARGS_1   None
552_0	COME_FROM         '214'
552_1	COME_FROM         '247'
552_2	COME_FROM         '292'
552_3	COME_FROM         '337'
552_4	COME_FROM         '370'
552_5	COME_FROM         '415'
552_6	COME_FROM         '475'
552_7	COME_FROM         '537'

552	LOAD_FAST         'finfo'
555	LOAD_ATTR         'flags'
558	LOAD_GLOBAL       'FieldFlags'
561	LOAD_ATTR         'DEPRECATED'
564	BINARY_AND        None
565	UNARY_NOT         None
566	POP_JUMP_IF_TRUE  '584'
569	LOAD_GLOBAL       'hasattr'
572	LOAD_FAST         'instance'
575	LOAD_FAST         'fname'
578	CALL_FUNCTION_2   None
581_0	COME_FROM         '566'
581	POP_JUMP_IF_FALSE '603'

584	LOAD_GLOBAL       'setattr'
587	LOAD_FAST         'instance'
590	LOAD_FAST         'fname'
593	LOAD_FAST         'value'
596	CALL_FUNCTION_3   None
599	POP_TOP           None
600	JUMP_FORWARD      '603'
603_0	COME_FROM         '600'

603	LOAD_GLOBAL       'IS_EDITOR'
606	POP_JUMP_IF_FALSE '38'
609	LOAD_FAST         'finfo'
612	LOAD_ATTR         'flags'
615	LOAD_GLOBAL       'FieldFlags'
618	LOAD_ATTR         'SAVE_AS_EDITOR_ONLY'
621	BINARY_AND        None
622_0	COME_FROM         '606'
622	POP_JUMP_IF_FALSE '38'

625	LOAD_FAST         'section'
628	LOAD_ATTR         'parentSection'
631	CALL_FUNCTION_0   None
634	STORE_FAST        'section'
637	JUMP_BACK         '38'
640	JUMP_BACK         '38'
643	POP_BLOCK         None
644_0	COME_FROM         '22'

644	LOAD_FAST         'instance'
647	RETURN_VALUE      None

Syntax error at or near `CONTINUE' token at offset 169

    def __decodeArray(self, itemType, ctx, section):
        result = []
        for iname, isection in section.items():
            if itemType == FieldTypes.VARINT:
                result.append(isection.asInt)
            elif itemType == FieldTypes.FLOAT:
                result.append(isection.asFloat)
            elif itemType >= FieldTypes.CUSTOM_TYPE_OFFSET:
                customType = itemType // FieldTypes.CUSTOM_TYPE_OFFSET
                ictx = (ctx, '{0} {1}'.format(iname, isection))
                result.append(self.__decodeCustomType(customType, ictx, isection))
            else:
                raise SerializationException('Unsupported item type')

        return result

    def __decodeEnum(self, value, enum):
        return decodeEnum(value, enum)[0]