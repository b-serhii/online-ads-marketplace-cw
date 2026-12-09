import assert from 'node:assert/strict';
import {suggestCategory} from '../frontend/src/services/category.ts';
for (const [id, title, description, expected] of [
    ['T08', 'ШАФА', 'Самовивіз', 'Дім і сад'],
    ['T09', 'Продам', 'шафа та смартфон', undefined],
    ['T10', 'Продам', 'Самовивіз', undefined],
]) {
    const actual = suggestCategory(title, description);
    assert.equal(actual, expected);
    console.log(id, actual ?? 'без підказки');
}
