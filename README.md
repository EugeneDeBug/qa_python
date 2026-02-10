# qa_python

def test_add_new_book_add_two_books  - проверка добавления двух разных книг в словарь
def test_initial_collection  -  проверка начального состояния объекта класса BooksCollector
def test_add_new_book_add_check_len_name - проверка граничных значений в названии книги при её добавлении
def test_add_new_book_duplicate  -  проверка добавления дубликата книги(находящейся уже в словаре)
def test_new_book_has_no_genre  -  проверка что метод добавляет книгу без жанра. Жанр не указывается
def test_set_book_genre_real_genre_and_unreal_genre  -  проверка установки существующего жанра и несуществующего жанра
def test_get_book_genre_one_book  -  проверка получения правильного жанра
def test_get_books_with_specific_genre_two_books  -  проверка, что метод возвращает список книг  с указанным жанром
def test_get_books_for_children  -  проверка что метод возвращает только книги без возрастного рейтинга 
def test_add_book_in_favorites_one_book  -  проверка что метод добавляет книгу в избранное
def test_delete_book_from_favorites_one_book  -  проверка что метод удаляет книгу из избранного 
def test_get_books_genre_two_books  -  проверка что метод выводит текущий словарь books_genre
