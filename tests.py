from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_genre()) == 2        


    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()
    
 # 1. Тесты для метода add_new_book
    def test_add_new_book_duplicate_name(self):
        collector = BooksCollector()
        collector.add_new_book('Книга')
        collector.add_new_book('Книга')  # пытаемся добавить повторно
        assert len(collector.get_books_genre()) == 1

    def test_add_new_book_too_long_name(self):
        collector = BooksCollector()
        long_name = 'А' * 41  # название длиной 41 символ
        collector.add_new_book(long_name)
        assert long_name not in collector.get_books_genre()

    def test_add_new_book_empty_name(self):
        collector = BooksCollector()
        collector.add_new_book('')  # пустое название
        assert '' not in collector.get_books_genre()

    # 2. Тесты для метода set_book_genre
    def test_set_book_genre_valid(self):
        collector = BooksCollector()
        collector.add_new_book('Гарри Поттер')
        collector.set_book_genre('Гарри Поттер', 'Фантастика')
        assert collector.get_book_genre('Гарри Поттер') == 'Фантастика'

    def test_set_book_genre_invalid_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Гарри Поттер')
        collector.set_book_genre('Гарри Поттер', 'Несуществующий жанр')
        assert collector.get_book_genre('Гарри Поттер') == ''

    def test_set_book_genre_book_not_exists(self):
        collector = BooksCollector()
        collector.set_book_genre('Несуществующая книга', 'Фантастика')
        assert collector.get_book_genre('Несуществующая книга') is None

    # 3. Тесты для метода get_book_genre
    def test_get_book_genre_existing_book(self):
        collector = BooksCollector()
        collector.add_new_book('Война и мир')
        collector.set_book_genre('Война и мир', 'Комедии')
        assert collector.get_book_genre('Война и мир') == 'Комедии'

    def test_get_book_genre_no_genre_set(self):
        collector = BooksCollector()
        collector.add_new_book('Книга без жанра')
        assert collector.get_book_genre('Книга без жанра') == ''

    # 4. Тесты для метода get_books_with_specific_genre
    def test_get_books_with_specific_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Мастер и Маргарита')
        collector.add_new_book('Идиот')
        collector.set_book_genre('Мастер и Маргарита', 'Фантастика')
        collector.set_book_genre('Идиот', 'Детективы')
        books = collector.get_books_with_specific_genre('Фантастика')
        assert books == ['Мастер и Маргарита']

    def test_get_books_with_specific_genre_empty(self):
        collector = BooksCollector()
        collector.add_new_book('Книга')
        collector.set_book_genre('Книга', 'Комедии')
        books = collector.get_books_with_specific_genre('Ужасы')
        assert books == []

    # 5. Тесты для метода get_books_genre
    def test_get_books_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Книга1')
        collector.add_new_book('Книга2')
        collector.set_book_genre('Книга1', 'Фантастика')
        expected = {'Книга1': 'Фантастика', 'Книга2': ''}
        assert collector.get_books_genre() == expected

    # 6. Тесты для метода get_books_for_children
    def test_get_books_for_children_excludes_age_rating(self):
        collector = BooksCollector()
        collector.add_new_book('Малыш и Карлсон')
        collector.add_new_book('Оно')
        collector.set_book_genre('Малыш и Карлсон', 'Мультфильмы')
        collector.set_book_genre('Оно', 'Ужасы')
        children_books = collector.get_books_for_children()
        assert 'Малыш и Карлсон' in children_books
        assert 'Оно' not in children_books

    def test_get_books_for_children_no_age_rating_books(self):
        collector = BooksCollector()
        collector.add_new_book('Страшная книга')
        collector.set_book_genre('Страшная книга', 'Ужасы')
        children_books = collector.get_books_for_children()
        assert children_books == []

    # 7. Тесты для метода add_book_in_favorites
    def test_add_book_in_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Три товарища')
        collector.add_book_in_favorites('Три товарища')
        assert 'Три товарища' in collector.get_list_of_favorites_books()

    def test_add_book_in_favorites_duplicate(self):
        collector = BooksCollector()
        collector.add_new_book('Книга')
        collector.add_book_in_favorites('Книга')
        collector.add_book_in_favorites('Книга')  # повторное добавление
        favorites = collector.get_list_of_favorites_books()
        assert favorites.count('Книга') == 1

    def test_add_book_in_favorites_not_exists(self):
        collector = BooksCollector()
        collector.add_book_in_favorites('Несуществующая книга')
        assert collector.get_list_of_favorites_books() == []

    # 8. Тесты для метода delete_book_from_favorites
    def test_delete_book_from_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Преступление и наказание')
        collector.add_book_in_favorites('Преступление и наказание')
        collector.delete_book_from_favorites('Преступление и наказание')
        assert 'Преступление и наказание' not in collector.get_list_of_favorites_books()

    def test_delete_book_from_favorites_not_exists(self):
        collector = BooksCollector()
        collector.add_new_book('Книга')
        collector.add_book_in_favorites('Книга')
        collector.delete_book_from_favorites('Несуществующая книга')
        assert collector.get_list_of_favorites_books() == ['Книга']

    # 9. Тесты для метода get_list_of_favorites_books
    def test_get_list_of_favorites_books_empty(self):
        collector = BooksCollector()
        assert collector.get_list_of_favorites_books() == []

    def test_get_list_of_favorites_books_with_books(self):
        collector = BooksCollector()
        collector.add_new_book('Книга1')
        collector.add_new_book('Книга2')
        collector.add_book_in_favorites('Книга1')
        collector.add_book_in_favorites('Книга2')
        favorites = collector.get_list_of_favorites_books()
        assert favorites == ['Книга1', 'Книга2']
