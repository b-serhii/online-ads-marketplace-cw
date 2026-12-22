import test from 'node:test';
import assert from 'node:assert/strict';
import { suggestCategory } from './category.ts';

test('returns a category for one unambiguous keyword', () => {
    assert.equal(suggestCategory('Шафа', 'Самовивіз'), 'Дім і сад');
});

test('ignores letter case when matching keywords', () => {
    assert.equal(suggestCategory('СМАРТФОН', 'Стан добрий'), 'Електроніка');
});

test('returns no recommendation when the text has no known keyword', () => {
    assert.equal(suggestCategory('Продам товар', 'Самовивіз'), undefined);
});

test('returns no recommendation when two categories have equal scores', () => {
    assert.equal(suggestCategory('Продам', 'шафа смартфон'), undefined);
});

test('uses the category with the greater number of matched terms', () => {
    assert.equal(suggestCategory('Диван і шафа', 'Для дому'), 'Дім і сад');
});
