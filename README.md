# qa_python
# Тесты для класса BooksCollector

## Описание тестов

Проект содержит юнит-тесты для класса `BooksCollector`, который управляет коллекцией книг с жанрами и избранным.

### Список реализованных тестов:

#### 1. Метод `add_new_book`
- `test_add_new_book_add_two_books` — проверка добавления двух книг
- `test_add_new_book_duplicate_name` — проверка, что книга не добавляется повторно
- `test_add_new_book_too_long_name` — проверка, что книга с названием > 40 символов не добавляется
- `test_add_new_book_empty_name` — проверка, что книга с пустым названием не добавляется

#### 2. Метод `set_book_genre`
- `test_set_book_genre_valid` — установка валидного жанра
- `test_set_book_genre_invalid_genre` — попытка установить несуществующий жанр
- `test_set_book_genre_book_not_exists` — попытка установить жанр для несуществующей книги

#### 3. Метод `get_book_genre`
- `test_get_book_genre_existing_book` — получение жанра существующей книги
- `test_get_book_genre_no_genre_set` — получение жанра книги, у которой жанр не установлен

#### 4. Метод `get_books_with_specific_genre`
- `test_get_books_with_specific_genre` — получение списка книг с определённым жанром
- `test_get_books_with_specific_genre_empty` — получение списка книг с жанром, которого нет

#### 5. Метод `get_books_genre`
- `test_get_books_genre` — проверка получения словаря с книгами и жанрами

#### 6. Метод `get_books_for_children`
- `test_get_books_for_children_excludes_age_rating` — проверка, что книги с возрастным рейтингом не попадают в список для детей
- `test_get_books_for_children_no_age_rating_books` — проверка, что книги с возрастным рейтингом не возвращаются

#### 7. Метод `add_book_in_favorites`
- `test_add_book_in_favorites` — добавление книги в избранное
- `test_add_book_in_favorites_duplicate` — проверка, что книга не добавляется повторно
- `test_add_book_in_favorites_not_exists` — попытка добавить несуществующую книгу

#### 8. Метод `delete_book_from_favorites`
- `test_delete_book_from_favorites` — удаление книги из избранного
- `test_delete_book_from_favorites_not_exists` — попытка удалить несуществующую книгу

#### 9. Метод `get_list_of_favorites_books`
- `test_get_list_of_favorites_books_empty` — получение пустого списка избранных книг
- `test_get_list_of_favorites_books_with_books` — получение списка с книгами

## Запуск тестов

```bash
pytest -v tests.py
