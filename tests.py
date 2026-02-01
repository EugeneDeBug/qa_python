import pytest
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

    def test_initial_collection(self):
        collector = BooksCollector()
        assert collector.books_genre == {}
        assert collector.favorites == []
        assert collector.genre == ['Фантастика', 'Ужасы', 'Детективы', 'Мультфильмы', 'Комедии']
        assert collector.genre_age_rating == ['Ужасы', 'Детективы']

    
    @pytest.mark.parametrize('book_name, test_count', [
    ('', 0),           # пустая строка - не должна добавиться
    ('A' * 41, 0),     # 41 символ - не должна добавиться
    ('A' * 40, 1),     # 40 символов -  должна добавиться
    ])
    def test_add_new_book_add_check_len_name(self, book_name, test_count):
        collector = BooksCollector()
        collector.add_new_book(book_name)
        assert len(collector.get_books_genre()) == test_count

    def test_add_new_book_duplicate(self,):
        collector = BooksCollector()
        collector.add_new_book('12 стульев')
        collector.add_new_book('12 стульев')
        assert len(collector.get_books_genre()) == 1

    
    def test_new_book_has_no_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Незнайка')
        assert collector.get_book_genre('Незнайка') == ''

    @pytest.mark.parametrize('book_name, genre, expected_genre', [
        ('Оно', 'Ужасы', 'Ужасы' ),     
        ('Оно', 'Несуществующий', ''),
        ])
    def test_set_book_genre_real_genre_and_unreal_genre(self, book_name, genre, expected_genre):
        collector = BooksCollector()
        if book_name == 'Оно':
            collector.add_new_book(book_name)
        collector.set_book_genre(book_name, genre)
        assert collector.get_book_genre(book_name) == expected_genre

    def test_get_book_genre_one_book(self):
        collector =BooksCollector()
        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Фантастика')
        assert collector.get_book_genre('Дюна') == 'Фантастика'

    def test_get_books_with_specific_genre_two_books(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Фантастика')
        collector.add_new_book('Аватар')
        collector.set_book_genre('Аватар', 'Фантастика')
        assert collector.get_books_with_specific_genre('Фантастика') == ['Дюна', 'Аватар']

    @pytest.mark.parametrize('book_genres, expected_books', [({'Дюна': 'Фантастика', 'Оно': 'Ужасы'}, ['Дюна']),
    ({'Винни Пух': 'Мультфильмы', 'Коломбо': 'Детективы'}, ['Винни Пух']),
    ({'Маска': 'Комедии'}, ['Маска'])
    ])
    def test_get_books_for_children(self, book_genres, expected_books):
        collector =BooksCollector()
        for book_name, genre in book_genres.items():
            collector.add_new_book(book_name)
            collector.set_book_genre(book_name, genre)

        assert sorted(collector.get_books_for_children()) == sorted(expected_books)

    def test_add_book_in_favorites_one_book(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Дюна')
        assert 'Дюна' in collector.get_list_of_favorites_books()
        assert len(collector.get_list_of_favorites_books()) == 1

    def test_delete_book_from_favorites_one_book(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Дюна')
        assert 'Дюна' in collector.get_list_of_favorites_books()
        collector.delete_book_from_favorites('Дюна')
        assert 'Дюна' not in collector.get_list_of_favorites_books()

    def test_get_books_genre_two_books(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_new_book('Незнайка')
        collector.set_book_genre('Дюна', 'Фантастика')
        collector.set_book_genre('Незнайка', 'Мультфильмы')

        expected_books_genre = {
        'Дюна': 'Фантастика',
        'Незнайка': 'Мультфильмы'
    }
        assert collector.get_books_genre() == expected_books_genre


    def test_get_list_of_favorites_books_one_book(self):
        collector = BooksCollector()
        collector.add_new_book('Книга по тестированию')
        collector.add_book_in_favorites('Книга по тестированию')

        assert collector.get_list_of_favorites_books() == ['Книга по тестированию']

        