const vocabulary: Record<string, string[]> = {
    'Електроніка': ['ноутбук', 'смартфон', 'монітор'],
    'Транспорт': ['автомобіль', 'мотоцикл', 'скутер'],
    'Нерухомість': ['квартира', 'будинок', 'гараж'],
    'Робота': ['вакансія', 'працевлаштування'],
    'Послуги': ['ремонт', 'репетитор', 'прибирання'],
    'Дім і сад': ['диван', 'шафа', 'саджанець'],
    'Одяг та взуття': ['куртка', 'черевики', 'сукня'],
    'Дитячий світ': ['візочок', 'брязкальце', 'іграшка'],
    'Спорт і хобі': ['гантелі', 'намет', 'ракетка'],
    'Тварини': ['кошеня', 'цуценя', 'акваріум'],
};

export function suggestCategory(title: string, description: string): string | undefined {
    const tokens = new Set((title + ' ' + description).toLocaleLowerCase('uk').match(/[а-яіїєґ]+/gu));
    const scores = Object.entries(vocabulary).map(([category, terms]) => ({
        category, score: terms.filter(term => tokens.has(term)).length,
    })).sort((a, b) => b.score - a.score);
    if (scores[0].score > scores[1].score) return scores[0].category;
}
